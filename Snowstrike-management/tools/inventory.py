"""Local Snowstrike manifests. No packaging, deployment, game writes or deletions."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tempfile
from datetime import datetime, timezone
from zipfile import ZipFile

LABELS = ("SOURCE", "ASSET", "RELEASE")
VERSION = r"[0-9]{1,5}(?:\.[0-9]{1,5}){1,3}"
ASSET = set(".wav .png .dat .webp .svg .ttf .woff .woff2 .jpg .jpeg .mp3 .mp4 .glb .gltf .gif .obj .ico .otf .ogg".split())
PRIVATE = set(".pk8 .pem .key .cer .p12 .pfx .db .sqlite .sqlite3 .db3 .keystore .jks .log .bak .bkp .env .jsonl .ssh .ovpn .mobileprovision .dmp .der .kdbx .ppk .p8".split())
ARCHIVES = {".zip", ".apk", ".ipa"}
EXCLUDE = {"snowstrike-management", "agents.md", "need_info.md"}
PROTECTED = {".git", ".ssh", "secrets", "playerdata", "knowledge.sqlite", "backups", "credentials",
             "snowstrike-management", ".snowstrike-host.json", "id_rsa", "id_ed25519", "transcripts",
             "backup-status.json", "need_info.md", "agents.md", ".npmrc", ".pypirc", ".codex", ".agents"}
SKIP = {"source": {"checks", "node_modules", "mobile/android/build", "mobile/ios/build"}}
ROOTS = ("project", "source", "mirror", "cloud")


def utc(stamp=None):
    dt = datetime.now(timezone.utc) if stamp is None else datetime.fromtimestamp(stamp, timezone.utc)
    return dt.isoformat(timespec="microseconds").replace("+00:00", "Z")


def read(path):
    return json.loads(path.read_text("utf-8-sig"))


def paths(root):
    cfg = read(Path(root) / "config/project.json")["paths"]
    result = {}
    for key in ROOTS:
        directory = Path(cfg[key])
        if not directory.is_absolute() or not directory.is_dir():
            raise ValueError(f"Missing or nonabsolute {key} directory. Check config/project.json.")
        result[key] = directory.resolve()
    return result


def protected(rel):
    for part in PurePosixPath(rel.replace("\\", "/").lower()).parts:
        if (part in PROTECTED or part.startswith((".env", ".host", "rollout-", "private_key"))
                or PurePosixPath(part).suffix in PRIVATE or re.search(
                    r"(\.sqlite(?:3)?|\.db)(?:[-.].*)?$|(?:^|[._ -])(?:secrets?|credentials?|tokens?|transcripts?|passwords?|private[-_]keys?|auth[-_]codes?)(?:$|[._ -])", part)):
            return True
    return False


def linked(p):
    return p.is_symlink() or getattr(p, "is_junction", lambda: False)()


def hashfile(p):
    with p.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()


def entry(base, file, root):
    before = file.stat()
    if not stat.S_ISREG(before.st_mode):
        raise ValueError("Special file detected. Resolve it before continuing.")
    digest = hashfile(file)
    after = file.stat()
    if before.st_mtime_ns != after.st_mtime_ns or before.st_size != after.st_size:
        raise ValueError("A game file changed while being inventoried. Retry against a stable tree.")
    return dict(root=root, path=file.relative_to(base).as_posix(), size=after.st_size,
                modified_utc=utc(after.st_mtime), sha256=digest)


def group(name, rel):
    if rel.suffix.lower() in ASSET or (name == "source" and rel.parts[0] == "assets"):
        return "ASSET"
    if (rel.suffix.lower() in ARCHIVES or rel.name.lower() in {"snowstrike.html", "snowstrikehost.cjs"}
            or (name == "project" and rel.parts[0].lower().startswith("snowstrike "))
            or (name == "mirror" and re.match(r"v[0-9]", rel.parts[0]))):
        return "RELEASE"
    return "SOURCE"


def fail(exc):
    raise exc


def walk(dirs, generated=False):
    groups = {key: [] for key in LABELS}
    excluded = {"private_or_links": 0, "generated": [], "repositories": []}
    for name, base in dirs.items():
        for current, folders, files in os.walk(base, onerror=fail):
            current = Path(current)
            for f in sorted(folders.copy(), key=str.lower):
                path = current / f
                rel = path.relative_to(base).as_posix()
                if f == ".git":
                    excluded["repositories"].append({"root": name, "path": current.relative_to(base).as_posix()})
                elif (name == "project" and rel.lower() in EXCLUDE) or (name == "mirror" and path == dirs["cloud"]):
                    pass
                elif linked(path) or protected(f):
                    excluded["private_or_links"] += 1
                elif rel.lower() in SKIP.get(name, set()):
                    if generated:
                        count, total = 0, 0
                        for parent, children, names in os.walk(path, onerror=fail):
                            children[:] = [n for n in children if not linked(Path(parent) / n) and not protected(n)]
                            for child in names:
                                p = Path(parent) / child
                                if not linked(p) and not protected(child):
                                    total += p.stat().st_size
                                    count += 1
                        excluded["generated"].append(dict(root=name, path=rel, count=count, bytes=total))
                    # The current APK is a product even though its toolchain lives beside it.
                    apk = path / "Snowstrike.apk"
                    if rel == "mobile/android/build" and apk.is_file() and not linked(apk):
                        groups["RELEASE"].append(entry(base, apk, name))
                else:
                    continue
                folders.remove(f)
            for f in files:
                p = current / f
                rel = p.relative_to(base)
                if name == "project" and rel.as_posix().lower() in EXCLUDE:
                    continue
                if linked(p) or protected(f):
                    excluded["private_or_links"] += 1
                    continue
                groups[group(name, rel)].append(entry(base, p, name))
    for items in groups.values():
        items.sort(key=key)
    return groups, excluded


def key(item):
    return item["root"], item["path"]


def digest(items):
    """Tree digest uses relative names and file contents, independent of local timestamps."""
    h = hashlib.sha256()
    for item in sorted(items, key=key):
        h.update((item["sha256"] + "  " + item["path"] + "\n").encode("utf-8"))
    return h.hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(repo), *args],
                                   env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_NO_LAZY_FETCH": "1"},
                                   stderr=subprocess.DEVNULL, timeout=30)


def git_state(repo):
    """Record only safe paths. Remote URLs and diffs may contain credentials."""
    if not (repo / ".git").exists():
        return {}
    lines = git(repo, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames").decode().split("\0")
    return dict(branch=git(repo, "branch", "--show-current").decode().strip(),
                head=git(repo, "rev-parse", "HEAD").decode().strip(),
                refs=git(repo, "branch", "--all", "--format=%(refname:short) %(objectname)").decode().splitlines(),
                changes=[{"change": line[:2], "path": line[3:]} for line in lines if line and not protected(line[3:])],
                history=git(repo, "log", "--all", "--format=%H %cI").decode().splitlines())


def worker_commits(repo, state):
    copies = {}
    for line in state.get("history", []):
        sha = line.split()[0]
        try:
            payload = git(repo, "show", sha + ":worker/index.js")
        except subprocess.CalledProcessError:
            continue
        copies.setdefault(hashlib.sha256(payload).hexdigest(), []).append(sha)
    return copies


def release_record(dirs, name, path, members, commits):
    """Only claim the scope proved by a matching embedded Cloud worker."""
    folder = dirs[name] / path
    package = folder / "Snowstrike-Source.zip"
    version = "unknown"
    sha = None
    status = "hashes only"
    if package.is_file() and not linked(package):
        with ZipFile(package) as archive:
            if "Snowstrike/package.json" in archive.namelist():
                raw = json.loads(archive.read("Snowstrike/package.json")).get("version", "")
                if re.fullmatch(VERSION, str(raw)):
                    version = str(raw)
            worker = "Snowstrike/Snowstrike-Cloud/worker/index.js"
            if worker in archive.namelist():
                match = commits.get(hashlib.sha256(archive.read(worker)).hexdigest(), [])
                if len(match) == 1:
                    sha = match[0]
    for item in members:
        if Path(item["path"]).suffix.lower() in ARCHIVES:
            with ZipFile(dirs[name] / item["path"]) as archive:
                if archive.testzip() is not None:
                    raise ValueError(f"Failed package CRC for {name} release {version}")
            status = "SHA-256 and ZIP CRC verified"
    return dict(root=name, path=path, version=version, sha256=digest(members), files=len(members),
                modified_utc=max(x["modified_utc"] for x in members), commit=sha, status=status,
                commit_scope="archived worker/index.js byte match only" if sha else "unverified")


def historical(dirs, groups, state):
    commits = worker_commits(dirs["cloud"], state)
    folders = {}
    for items in groups.values():
        for row in items:
            name, file = key(row)
            top = file.split("/")[0]
            if name not in ("project", "mirror"):
                continue
            if "/" not in file:
                if file.startswith("Snowstrike") and Path(file).suffix.lower() in ARCHIVES | {".html", ".cjs"}:
                    folders.setdefault((name, "."), []).append(row)
            elif re.fullmatch("Snowstrike " + VERSION, top, re.I) or re.match(r"v[0-9]", top):
                folders.setdefault((name, top), []).append(row)
    return [release_record(dirs, *pair, items, commits) for pair, items in sorted(folders.items())]


def manifest(root, label):
    return Path(root) / "manifests" / (label + "_MANIFEST.json")


def registry(root):
    return Path(root) / "manifests/RELEASE_REGISTRY.json"


def write_json(file, data, replace=False):
    raw = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    if not replace:
        with file.open("x", encoding="utf-8", newline="\n") as output:
            output.write(raw)
    else:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=file.parent,
                                         delete=False) as pending:
            pending.write(raw)
            pending.flush()
            os.fsync(pending.fileno())
        os.replace(pending.name, file)


def inventory(root, write=False):
    """Default to a read-only preview. A frozen baseline is never overwritten."""
    dirs = paths(root)
    if write and any(manifest(root, label).exists() for label in LABELS):
        raise FileExistsError("Baseline already present. Use verify and preserve the original manifests.")
    recorded = utc()
    state = git_state(dirs["cloud"])
    groups, excluded = walk(dirs, generated=True)
    releases = historical(dirs, groups, state)
    if write:
        (Path(root) / "manifests").mkdir(exist_ok=True)
        for label, files in groups.items():
            payload = dict(schema=1, type=label, created_utc=recorded, algorithm="SHA-256", files=files)
            if label == "SOURCE":
                payload.update(git=state, excluded=excluded)
            if label == "RELEASE":
                payload.update(releases=releases)
            write_json(manifest(root, label), payload)
    return dict(ok=True, written=write, counts={n: len(v) for n,v in groups.items()},
                bytes=sum(x["size"] for v in groups.values() for x in v), releases=len(releases),
                git_head=state.get("head"), changes=len(state.get("changes", [])), excluded=excluded)


def verify(root):
    """Compare bytes to baseline plus additive releases. Never update recorded hashes."""
    dirs = paths(root)
    baseline = [read(manifest(root, label)) for label in LABELS]
    registered = read(registry(root)) if registry(root).exists() else {"files": []}
    index = {key(item): item for group_data in [*baseline, registered] for item in group_data["files"]}
    scan, _ = walk(dirs)
    found = {key(item): item for members in scan.values() for item in members}
    missing = sorted(index.keys() - found.keys())
    extra = sorted(found.keys() - index.keys())
    changed = sorted(k for k in index.keys() & found.keys() if found[k]["sha256"] != index[k]["sha256"])
    current_git = git_state(dirs["cloud"])
    git_unchanged = current_git == baseline[0].get("git", {})
    names = lambda keys: [n + "/" + s for n, s in keys]
    return dict(ok=not (missing or extra or changed) and git_unchanged, expected=len(index), scanned=len(found),
                verified=len(index)-len(missing)-len(changed), added=names(extra), missing=names(missing),
                changed=names(changed), git_unchanged=git_unchanged,
                counts={label:len(files) for label, files in scan.items()})


def duplicates(root):
    """Return live asset duplicate groups. Do not suggest removing release copies."""
    files, _ = walk(paths(root))
    grouped = {}
    for item in files["ASSET"]:
        grouped.setdefault(item["sha256"], []).append("/".join(key(item)))
    groups = [{"sha256": digest, "copies": copies} for digest, copies in grouped.items() if len(copies)>1]
    return dict(ok=True, assets=len(files["ASSET"]), duplicate_groups=len(groups), groups=groups)


def check_package(file):
    """Reject common private paths and opaque nested archives. Never extract a release."""
    with ZipFile(file) as z:
        known = set()
        total = 0
        for info in z.infolist():
            raw = info.filename.replace("\\", "/")
            path = PurePosixPath(raw)
            normal = path.as_posix().lower().rstrip("/")
            total += info.file_size
            if (normal in known or ":" in raw or ".." in path.parts or path.is_absolute() or
                    protected(raw) or info.flag_bits & 1 or stat.S_ISLNK(info.external_attr >> 16)
                    or path.suffix.lower() in ARCHIVES | {".tar", ".gz", ".rar", ".7z", ".tgz"}
                    or any(part.endswith((" ", ".")) for part in path.parts)
                    or total > 2 * 1024 ** 3):
                raise ValueError("Unapproved, duplicate, oversized, nested or private archive entry. Review privately.")
            known.add(normal)
        if z.testzip() is not None:
            raise ValueError("Archive CRC failed.")


def normalized(version):
    nums = [int(x) for x in version.split(".")]
    while len(nums)<3:
        nums.append(0)
    return tuple(nums)


def register(root, version, commit=None, apply=False):
    """Record an already-built, reviewed Snowstrike X.Y directory. No creation or distribution."""
    if not isinstance(version, str) or not re.fullmatch(VERSION, version):
        raise ValueError("Use a numeric version like 3.6 or 3.6.1.")
    if commit is not None and not re.fullmatch(r"[0-9a-fA-F]{7,40}", str(commit)):
        raise ValueError("Use a verified Cloud commit ID or omit --commit.")
    dirs = paths(root)
    base = dirs["project"]
    rel = "Snowstrike " + version
    folder = base / rel
    if linked(folder) or not folder.is_dir() or folder.resolve().parent != base:
        raise ValueError("Expected a real Snowstrike version directory directly under the project root.")
    target = registry(root)
    if linked(target):
        raise ValueError("Release registry must be an ordinary management file.")
    previous = read(target) if target.exists() else {"schema": 1, "files": [], "releases": []}
    for r in read(manifest(root, "RELEASE"))["releases"] + previous["releases"]:
        if r["path"] == rel or (re.fullmatch(VERSION, r["version"]) and normalized(r["version"]) == normalized(version)):
            raise ValueError("Version is already registered. Historical releases must be preserved.")
    members = []
    for current, folders, files in os.walk(folder, onerror=fail):
        for f in [*folders, *files]:
            candidate = Path(current) / f
            if protected(f) or linked(candidate):
                raise ValueError("Linked or private item detected in release tree. Review privately.")
        for f in files:
            p = Path(current) / f
            suffix = p.suffix.lower()
            if suffix in {".rar", ".7z", ".tar", ".gz", ".tgz"}:
                raise ValueError("Opaque archive formats cannot be registered automatically.")
            if suffix in ARCHIVES:
                check_package(p)
            members.append(entry(base, p, "project"))
    if not members or not any(Path(m["path"]).suffix.lower() in ARCHIVES | {".html"} for m in members):
        raise ValueError("No game packages were found.")
    repo = dirs["cloud"]
    rec = release_record(dirs, "project", rel, members, worker_commits(repo, git_state(repo)))
    if rec["version"] != "unknown" and normalized(rec["version"]) != normalized(version):
        raise ValueError("Version disagrees with Snowstrike-Source.zip.")
    if commit is not None and not (rec["commit"] or "").startswith(str(commit).lower()):
        raise ValueError("Commit must match the archived Cloud worker. Omit if unverified.")
    if rec["version"] == "unknown":
        rec["version"] = version
    rec["registered_utc"] = utc()
    if apply:
        # Do not race a second writer. Lock only the management registry.
        lock = target.with_suffix(".lock")
        with lock.open("x", encoding="utf-8"):
            pass
        try:
            if target.exists() and read(target) != previous:
                raise ValueError("Concurrent release registration. Retry.")
            previous["releases"].append(rec)
            previous["files"].extend(sorted(members, key=key))
            write_json(target, previous, replace=True)
        finally:
            lock.unlink()
    return dict(ok=True, registered=bool(apply), release=rec)
