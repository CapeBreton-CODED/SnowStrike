"""Offline Snowstrike regression checks. Run the reviewed suite on disposable copies only."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone

# Include the PC runtime and the in-memory/loopback tests only. Never traverse
# account data, mobile SDKs, a deployed service, previous checks or releases.
INPUTS = (
    "package.json", "package-lock.json", "build.mjs", "pc-config.mjs", "start.mjs",
    "server.mjs", "public-link.mjs", "Snowstrike.config.js", "mobile/pwa.mjs",
    "mobile/icons/icon-*.png", "assets/effects.wav", "src/*.js", "src/*.html",
    "src/*.css", "tests/*.test.js", "account-service/*.sql", "account-service/*.js",
    "account-service/*.mjs", "account-service/package.json"
)
EXPECTED = {"build": "node build.mjs", "test": "node --test tests/*.test.js"}
PRODUCTS = ("Snowstrike.html", "SnowstrikeHost.cjs")

# Preserve a clean fake profile for account backup tests and allow loopback WS/HTTP.
# This is a guard against accidental network usage by reviewed tests, not a sandbox.
GUARD = r"""
const net = require('node:net')
const connect = net.Socket.prototype.connect
net.Socket.prototype.connect = function (...args) {
  const a = Array.isArray(args[0]) ? args[0][0] : args[0]
  const remote = typeof a === 'object' ? a?.host : typeof args[1] === 'string' ? args[1] : ''
  if (remote && !['localhost','127.0.0.1','::1'].includes(remote))
    throw new Error('Only local regression sockets are allowed')
  return connect.apply(this, args)
}
"""

SMOKE = r"""
import {chromium} from 'playwright'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import {createHash} from 'node:crypto'
import {PNG} from 'pngjs'
import assert from 'node:assert/strict'
const browser = await chromium.launch({executablePath:process.env.SS_TEST_BROWSER,
  args:['--enable-unsafe-swiftshader','--disable-background-networking','--disable-sync']})
const evidence = {browser:browser.version(),screens:[]}
try {
  for (const [width,height,touch] of [[1280,720,false],[390,844,true],[844,390,true]]) {
    const context = await browser.newContext({hasTouch:touch,isMobile:touch,viewport:{width,height},
      serviceWorkers:'block',offline:true,deviceScaleFactor:1})
    await context.route('**/*', r => r.request().url().startsWith('file:') ? r.continue() : r.abort())
    const p = await context.newPage()
    p.setDefaultTimeout(15000)
    let errors=0
    p.on('pageerror',()=>errors++)
    const press = selector => touch ? p.locator(selector).tap() : p.locator(selector).click()
    await p.goto(pathToFileURL(resolve('Snowstrike.html')).href)
    await press('#play')
    await p.waitForSelector('#warPage #readyUp')
    await p.evaluate(async()=>{await document.fonts.ready})
    await p.mouse.move(1,1)
    await p.waitForTimeout(550)
    assert.equal(await p.locator('#warPage .wpLevel:visible').count(),2)
    // Exclude the animated game world, outer shadow and rounded corners.
    const frame = await p.locator('#warPage').boundingBox()
    const clip = {x:Math.ceil(frame.x+12), y:Math.ceil(frame.y+21),
      width:Math.floor(frame.width-24), height:Math.floor(frame.height-42)}
    const pixels = PNG.sync.read(await p.screenshot({clip,animations:'disabled'}))
    const sha256 = createHash('sha256').update(pixels.data).digest('hex')
    assert.ok(new Set(pixels.data).size>32)
    await press('#warPage #readyUp')
    await p.waitForSelector('#game')
    const field = await p.locator('#world').evaluate(c=>c.width>0&&c.height>0)
    assert.ok(field)
    assert.equal(errors,0)
    evidence.screens.push({width,height,touch,clip,sha256,battleStarted:true,errors})
    await context.close()
  }
  console.log(JSON.stringify(evidence))
} finally {await browser.close()}
"""


def _hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _copy(source, work):
    for pattern in INPUTS:
        for path in source.glob(pattern):
            if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(source):
                raise ValueError("Unsafe regression input path")
            rel = path.relative_to(source)
            if path.name.startswith(".") or re.search(r"private|credential|secret|password|token", path.name, re.I):
                raise ValueError("Sensitive name in test inputs")
            dest = work / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dest)
    package = json.loads((work / "package.json").read_text("utf-8"))
    if package.get("name") != "snowstrike" or any(
        package.get("scripts", {}).get(k) != v for k, v in EXPECTED.items()
    ):
        raise ValueError("Review the changed game test/build commands before executing them")
    deps = source / "node_modules"
    if not deps.is_dir() or not deps.resolve().is_relative_to(source):
        raise ValueError("Install the locked development dependencies in the source workspace first")

    def ignore(folder, names):
        omit = set()
        for name in names:
            p = Path(folder, name)
            if p.is_symlink() or getattr(p,"is_junction",lambda: False)():
                raise ValueError("Linked dependency requires manual review")
            if name.lower().startswith((".git", ".npmrc", ".env")) or p.suffix.lower() in {
                ".db", ".sqlite", ".pk8", ".pfx", ".p12", ".key", ".pem", ".keystore", ".jks"
            }:
                omit.add(name)
        return omit

    shutil.copytree(deps, work / "node_modules", ignore=ignore)
    return package.get("version")


def _env(work):
    # Use only platform settings. No user-provided tokens, NODE_OPTIONS, database
    # URLs or existing login profiles are passed to npm, Node or the test browser.
    allow = {"PATH", "PATHEXT", "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC",
             "PROCESSOR_ARCHITECTURE", "NUMBER_OF_PROCESSORS", "PROGRAMFILES",
             "PROGRAMFILES(X86)", "PROGRAMW6432", "SYSTEMDRIVE", "PROGRAMDATA", "LANG"}
    env = {k:v for k,v in os.environ.items() if k.upper() in allow}
    profile = work / "profile"
    profile.mkdir()
    for key in ("HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA"):
        env[key] = str(profile)
    scratch = work / "run"
    scratch.mkdir()
    for key in ("TEMP", "TMP", "TMPDIR"):
        env[key] = str(scratch)
    browsers = os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or (
        str(Path(os.environ["LOCALAPPDATA"]) / "ms-playwright") if "LOCALAPPDATA" in os.environ else ""
    )
    if browsers:
        env["PLAYWRIGHT_BROWSERS_PATH"] = browsers
        # Windows workstations may cache a compatible headless Chromium revision
        # from a previous build. Report the precise runtime in every result.
        shells = Path(browsers).glob("chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe")
        installed = [p for p in shells if p.is_file() and p.resolve().is_relative_to(Path(browsers).resolve())]
        if installed:
            env["SS_TEST_BROWSER"] = str(max(installed, key=lambda p: p.stat().st_mtime_ns))
    env.update(NPM_CONFIG_OFFLINE="true", NPM_CONFIG_IGNORE_SCRIPTS="true",
               NPM_CONFIG_UPDATE_NOTIFIER="false", NPM_CONFIG_CACHE=str(profile / "npm"),
               NODE_OPTIONS='--require "' + (work / "loopback.cjs").as_posix() + '"',
               NO_COLOR="1", CI="true")
    return env


def _run(command, work, env):
    result = subprocess.run(command, cwd=work, env=env, timeout=170, capture_output=True,
                            text=True, encoding="utf-8", errors="replace",
                            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    # Raw command output can contain paths and fixtures. Retain aggregate results only.
    return result.returncode, result.stdout


def _counts(output):
    return {k:int(v) for k,v in re.findall(r"(?m)^(?:#|ℹ)\s+(tests|pass|fail|skipped|cancelled|todo)\s+(\d+)", output)}


def run(root):
    """Return a safe report. Keep the first and every subsequent run distinct."""
    root = Path(root).resolve()
    now = datetime.now(timezone.utc)
    name = "regression-" + now.strftime("%Y%m%dT%H%M%S%fZ") + ".json"
    report = dict(ok=False, timestamp=now.isoformat(), report="reports/"+name,
                  scope="Disposable PC build, Node fixtures, loopback multiplayer and offline Chromium",
                  limitations="No physical devices, hosted matches, production player data or native signing",
                  tests={}, build={}, visual={}, commands=["npm run build","npm test"])
    step = "prepare disposable workspace and installed dependencies"
    try:
        config = json.loads((root / "config/project.json").read_text("utf-8"))
        source = Path(config["paths"]["source"]).resolve(strict=True)
        npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
        node = shutil.which("node")
        if not npm or not node:
            raise FileNotFoundError("Node or npm missing")
        with tempfile.TemporaryDirectory(prefix="ss-check-") as temp:
            work = Path(temp)
            report["game_source_version"] = _copy(source, work)
            (work / "loopback.cjs").write_text(GUARD,encoding="utf-8")
            (work / "smoke.mjs").write_text(SMOKE,encoding="utf-8")
            env = _env(work)
            step = "npm run build on test copy"
            code, _ = _run([npm, "run", "build"], work, env)
            if code:
                raise RuntimeError("build exited with nonzero status")
            for product in PRODUCTS:
                built = _hash(work/product)
                existing = _hash(source/product) if (source/product).is_file() else None
                report["build"][product] = {"sha256":built,"matches_existing":built==existing}
            step = "npm test on test copy"
            code, stdout = _run([npm, "test"], work, env)
            counts = _counts(stdout)
            report["tests"] = dict(counts,exit_code=code)
            step = "Chromium offline WebGL and War Page checks"
            code, stdout = _run([node, "smoke.mjs"], work, env)
            if code:
                raise RuntimeError("browser exited with nonzero status")
            report["visual"] = json.loads(stdout.strip().splitlines()[-1])
            identical = all(v["matches_existing"] for v in report["build"].values())
            passed = (not report["tests"]["exit_code"] and counts.get("tests",0)>0 and
                      counts.get("pass")==counts["tests"] and counts.get("fail")==0)
            report["ok"] = identical and passed and len(report["visual"]["screens"]) == 3
            report["summary"] = (
                f"{counts.get('pass',0)} of {counts.get('tests',0)} tests passed. "
                f"PC builds {'match' if identical else 'require comparison'}. "
                "Three offline viewports entered a solo match."
            )
    except (OSError, ValueError, RuntimeError, KeyError, IndexError, subprocess.SubprocessError) as exc:
        report["ok"] = False
        report["summary"] = f"Could not finish {step} ({type(exc).__name__}). Check local prerequisites."
    destination = root / report["report"]
    destination.parent.mkdir(exist_ok=True)
    with destination.open("x",encoding="utf-8") as out:
        json.dump(report,out,indent=2)
        out.write("\n")
    return report


if __name__ == "__main__":
    result = run(Path(__file__).resolve().parents[1])
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["ok"] else 1)
