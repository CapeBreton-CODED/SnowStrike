import {DatabaseSync} from 'node:sqlite'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {join,dirname,basename} from 'node:path'
import {createPrivateKey,sign,randomBytes} from 'node:crypto'
import {getCACertificates,setDefaultCACertificates} from 'node:tls'
import {maintain,verify,validateSummary} from './maintenance.mjs'
import {migrate} from './sqlite.mjs'
import {isDeepStrictEqual} from 'node:util'
const directory=fileURLToPath(new URL('./',import.meta.url))
// Resolve installed files independently of the interactive desktop or environment.
const installed=process.argv.includes('--installed')
if(installed&&(basename(directory)!=='BackupTools'||basename(dirname(directory))!=='PlayerData'))
  throw Error('The background task must use the installed Snowstrike backup tools.')
export const home=installed?dirname(directory):join(process.env.LOCALAPPDATA||process.env.HOME,'Snowstrike','PlayerData')
const origin='https://snowstrike-arena.relaxedfoal513.chatgpt.site'
const tables=['players','player_moves','online_results']
export async function download(dest,url=origin,{automatic=false}={}){
  if(url!==origin&&!/^http:\/\/127\.0\.0\.1:\d+$/.test(url))throw Error('Unknown origin')
  setDefaultCACertificates([...getCACertificates('default'),...getCACertificates('system')])
  const key=createPrivateKey({key:readFileSync(join(home,'owner.pk8')),type:'pkcs8',format:'der'})
  async function fetchPage(table,after=0){
    const expires=Date.now()+60000,nonce=randomBytes(16).toString('hex')
    const msg=Buffer.from(JSON.stringify(['snowstrike-v1',table,after,expires,nonce]))
    const signature=sign('sha256',msg,{key,dsaEncoding:'ieee-p1363'}).toString('base64')
    const response=await fetch(url+'/owner/snapshot',{method:'POST',redirect:'error',signal:AbortSignal.timeout(30000),
      headers:{'Content-Type':'application/json'},body:JSON.stringify({table,after,expires,nonce,signature})})
    if(!response.ok)throw Error('Snapshot request failed ('+response.status+'). Check the host, clock and owner key.')
    return response.json()
  }
  return maintain(dest,automatic,async(file,prior)=>{
    let start=validateSummary(await fetchPage('summary'))
    if(prior&&isDeepStrictEqual(start,prior))return {summary:start,changed:false}
    const db=new DatabaseSync(file)
    try{
      migrate(db,directory)
      for(let run=0;run<4;run++){
        if(run)start=validateSummary(await fetchPage('summary'))
        db.exec('BEGIN IMMEDIATE')
        try{
          for(const table of tables){
            const cols=db.prepare('PRAGMA table_info('+table+')').all().map(c=>c.name)
            const insert=db.prepare('INSERT INTO '+table+' ('+cols.join()+') VALUES ('+cols.map(()=>'?').join()+')')
            let after=0,total=0
            while(total<start[table]){
              const {rows}=await fetchPage(table,after)
              if(!rows.length)break
              for(const row of rows){
                if(!(row.page>after))throw Error('Bad export page')
                insert.run(...cols.map(c=>row[c]))
                after=row.page
                total++
              }
            }
          }
          const end=validateSummary(await fetchPage('summary'))
          if(!isDeepStrictEqual(start,end)||tables.some(t=>db.prepare('SELECT count(*) AS n FROM '+t).get().n!==start[t])){
            db.exec('ROLLBACK')
            continue
          }
          if(!isDeepStrictEqual(verify(db),start))throw Error('Inconsistent snapshot totals.')
          db.exec('COMMIT')
          return {summary:end,changed:true}
        }catch(e){if(db.isTransaction)db.exec('ROLLBACK');throw e}
      }
    }finally{db.close()}
    throw Error('Players were still saving. Retry when the server is quiet.')
  },installed)
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
  const dest=join(home,'Snowstrike.sqlite')
  const automatic=process.argv.includes('--auto')
  try{
    const summary=await download(dest,origin,{automatic})
    console.log('Verified '+summary.players+' players, '+summary.player_moves+' save operations and '+summary.online_results+' online results.')
    console.log(dest)
  }catch(error){
    if(error.errcode===5){
      console.log('Another backup is running. Check Backup status before transfer.')
      if(!automatic||installed)process.exitCode=1
    }else{
      console.error('Backup could not finish. See Backup status and check the connection, key and disk.')
      process.exitCode=1
    }
  }
}
