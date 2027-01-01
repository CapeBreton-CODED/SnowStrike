import {DatabaseSync} from 'node:sqlite'
import {createHash,randomBytes} from 'node:crypto'
import {join,dirname,basename} from 'node:path'
import {readFileSync,existsSync,writeFileSync,renameSync,unlinkSync,mkdirSync,copyFileSync,readdirSync,openSync,readSync,closeSync,constants} from 'node:fs'
import {isDeepStrictEqual} from 'node:util'

const day=86400000
const stamp=()=>new Date().toISOString()
const token=()=>randomBytes(8).toString('hex')
const snapshotName=/^Snowstrike-\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}-\d{3}Z-[0-9a-f]{16}\.sqlite$/
const countSQL='SELECT count(*) AS players,coalesce(sum(rev),0) AS revisions,coalesce(sum(created),0) AS created,(SELECT count(*) FROM player_moves) AS player_moves,(SELECT count(*) FROM online_results) AS online_results FROM players'
export function validateSummary(data){
  for(const key of ['players','revisions','created','player_moves','online_results']){
    if(!Number.isSafeInteger(data?.[key])||data[key]<0)throw Error('Invalid snapshot totals.')
  }
  if(data.revisions!==data.player_moves)throw Error('Inconsistent snapshot totals.')
  return data
}
export function verify(db){
  const totals=validateSummary({...db.prepare(countSQL).get()})
  if(db.prepare('PRAGMA foreign_key_check').get()||
    db.prepare('PRAGMA integrity_check').get().integrity_check!=='ok'||
    db.prepare('SELECT 1 FROM players WHERE NOT json_valid(progress) OR rev!=(SELECT count(*) FROM player_moves WHERE player_id=players.id) LIMIT 1').get()||
    ['player_sessions','matches','request_limits'].some(t=>db.prepare('SELECT 1 FROM '+t+' LIMIT 1').get()))
    throw Error('Database integrity check failed.')
  return totals
}
function idle(dest){
  if(['-wal','-shm','-journal'].some(s=>existsSync(dest+s)))throw Error('Close the local SQLite viewer first.')
}
function digest(path){
  const fd=openSync(path,'r')
  try{
    const hasher=createHash('sha256'),buf=Buffer.alloc(1024*256)
    for(let n;(n=readSync(fd,buf,0,buf.length,null));)hasher.update(buf.subarray(0,n))
    return hasher.digest('hex')
  }finally{closeSync(fd)}
}
function previous(path){
  if(!existsSync(path))return null
  const db=new DatabaseSync(path,{readOnly:true})
  try{return {summary:verify(db),sha256:digest(path)}}finally{db.close()}
}
function statusFile(path,record){
  const stage=path+'.'+token()+'.partial'
  try{
    writeFileSync(stage,JSON.stringify(record,null,2)+'\n',{mode:0o600,flag:'wx',flush:true})
    renameSync(stage,path)
  }finally{if(existsSync(stage))unlinkSync(stage)}
}
function archive(path,dir,hash){
  mkdirSync(dir,{recursive:true,mode:0o700})
  const name=join(dir,'Snowstrike-'+stamp().replace(/[:.]/g,'-')+'-'+token()+'.sqlite')
  const stage=name+'.partial'
  try{
    copyFileSync(path,stage,constants.COPYFILE_EXCL)
    if(digest(stage)!==hash)throw Error('Recovery copy verification failed.')
    renameSync(stage,name)
  }finally{if(existsSync(stage))unlinkSync(stage)}
}
function rotate(dir){
  if(!existsSync(dir))return 0
  const files=readdirSync(dir,{withFileTypes:true})
    .filter(x=>x.isFile()&&snapshotName.test(x.name)).map(x=>x.name).sort().reverse()
  const oldest='Snowstrike-'+new Date(Date.now()-7*day).toISOString().replace(/[:.]/g,'-')
  for(const [i,name] of files.entries()){
    const path=join(dir,name)
    if(i>=24||name<oldest)unlinkSync(path)
  }
  return readdirSync(dir).filter(x=>snapshotName.test(x)).length
}
function problem(e){
  // Do not log response bodies, query values, user names or paths.
  const message=String(e?.message||'')
  if(message.includes('viewer')||['EPERM','EBUSY'].includes(e?.code))return 'The database is busy. Close any SQLite viewer.'
  if(e?.code==='ENOSPC')return 'The backup disk is full.'
  if(['EACCES','ENOENT'].includes(e?.code))return 'Check owner key access and the backup folder.'
  if(/403|401/.test(message))return 'Check the PC clock and the export signing key.'
  if(/server is quiet/.test(message))return 'Players were saving throughout the download. The next check will retry.'
  if(/fetch|timeout|Snapshot request/i.test(message)||e?.name==='TimeoutError')return 'Cannot reach the game server. The next check will retry.'
  return 'Could not verify or save the backup. Check disk access and run a manual refresh.'
}

// SQLite releases this separate lock automatically if the PC loses power.
// It coordinates the installed task, the portable copy and manual refreshes.
export async function maintain(dest,automatic,pull,background=false){
  const root=dirname(dest),history=join(root,'History'),status=join(root,'backup-status.json')
  const lock=new DatabaseSync(dest+'.lock')
  const stage=dest+'.'+token()+'.partial'
  try{
    lock.exec('PRAGMA busy_timeout=3000; BEGIN IMMEDIATE')
    let old={}
    try{old=JSON.parse(readFileSync(status,'utf8'))||{}}catch{}
    const lastAttempt=stamp()
    try{
      // Remove only interrupted staging files from this backup tool.
      for(const f of readdirSync(root)){
        for(const prefix of [basename(dest)+'.','backup-status.json.']){
          if(f.startsWith(prefix)&&/^[0-9a-f]{16}\.partial(?:-journal)?$/.test(f.slice(prefix.length)))unlinkSync(join(root,f))
        }
      }
      idle(dest)
      let prior=null
      try{prior=previous(dest)}catch(e){
        if(e.code!=='ERR_SQLITE_ERROR'&&!/integrity check|snapshot totals/.test(e.message))throw e
      }
      const age=Date.now()-Date.parse(old.lastDownload)
      const reuse=automatic&&prior&&age>=0&&age<day&&prior.sha256===old.sha256&&
        isDeepStrictEqual(prior.summary,old.summary)
      const {summary,changed}=await pull(stage,reuse?prior.summary:null)
      idle(dest)
      const sha256=changed?digest(stage):prior.sha256
      if(changed){
        if(prior&&prior.sha256!==sha256&&(!old.sha256||old.sha256===prior.sha256))archive(dest,history,prior.sha256)
        idle(dest)
        renameSync(stage,dest)
      }
      const lastSuccess=stamp()
      const record={state:changed?'updated':'current',lastAttempt,lastSuccess,
        lastBackgroundSuccess:background?lastSuccess:old.lastBackgroundSuccess,
        lastDownload:changed?lastSuccess:old.lastDownload,summary,sha256,historyCount:rotate(history),lastError:null}
      statusFile(status,record)
      return summary
    }catch(e){
      statusFile(status,{...old,state:'failed',lastAttempt,lastError:problem(e)})
      throw e
    }finally{if(existsSync(stage))unlinkSync(stage)}
  }finally{lock.close()}
}
