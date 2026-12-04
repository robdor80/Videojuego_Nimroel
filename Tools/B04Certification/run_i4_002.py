"""Focal I4-002 historical recertification. No production changes."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

CORE = "ecd1ca80f8ed75919b2a9f83b50dd8938170b243"
CONSUMER = "223f1e49adfbc73be6a80c6ce36e7aab506450c2"
PIN = "4f282863737bcd8f5add401202a9e1064c133672"
GODOTCPP = "e83fd0904c13356ed1d4c3d09f8bb9132bdc6b77"
JSONCONS = "bcb44594c50c495ee1e690602cdd71455942ad0e"
ZIP_SHA = "566b37e61608300629191ac880a18ec37704414e212ea0000e93950a715eb0eb"
SLOT_SHA = "177aaaae55e4ae5e52a11fb20ee5e9ed0f43a61da22b2f909580746f41a51c60"
PAYLOAD_SHA = "274861c8d67d1da117f1a1b58f416b7d5b323d80dc981a9601c2405309090e8d"
HISTORICAL = {
    "replay_b04.py": "667b7d62c8ee0dbea3a478977c67405249c9bd1c7381df69302d1436676fbc20",
    "b04_boundary.gd": "8a77d9c7c7030867d448b3dc4ce41a4d2b635f6ad2c7bf9e0f60ddac68432305",
    "treskal.nimv001": SLOT_SHA,
    "i4-witness.json": "11b5a2d7a49bb6a1846c1d83b0c94ebf8f3ded11a198eb93b55a1dbe45cf81f6",
}
EXPECTED_BOUNDARY = {"catalogue": 21, "corrupt": 5, "future": 2, "lock": "CONTENT_UNTRUSTED_RELEASE", "truncated": 5}
HERE = Path(__file__).resolve().parent

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def cmd(args, cwd=None, log=None, timeout=1800, env=None):
    args = [str(x) for x in args]
    print("+", *args, flush=True)
    p = subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, timeout=timeout)
    if log is not None:
        log.write_bytes(p.stdout)
    output = p.stdout.decode("utf-8", errors="replace")
    print(output, flush=True)
    p.check_returncode()
    return output

def git(root, *args):
    return cmd(["git", "-C", root, *args]).strip()

def require_checkout(root, revision):
    assert git(root, "rev-parse", "HEAD") == revision
    assert not git(root, "status", "--porcelain", "--untracked-files=no")

def checkout(root, repository, revision, sparse=None):
    root.mkdir()
    git(root, "init")
    git(root, "config", "core.longpaths", "true")
    git(root, "config", "core.autocrlf", "false")
    git(root, "remote", "add", "origin", "https://github.com/" + repository + ".git")
    git(root, "fetch", "--depth=1", "--no-tags", "origin", revision)
    if sparse:
        git(root, "sparse-checkout", "init", "--cone")
        git(root, "sparse-checkout", "set", *sparse)
    git(root, "checkout", "--detach", revision)
    require_checkout(root, revision)

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def report(output, marker):
    assert "ERROR:" not in output
    matches = re.findall(r"(?m)^" + marker + r" (.*)$", output)
    assert len(matches) == 1, matches
    value = json.loads(matches[0])
    assert value["ok"] is True and not value["errors"]
    return value

def main():
    assert sys.platform == "win32", "Windows x64 only"
    os.environ.update(GIT_LFS_SKIP_SMUDGE="1", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    work = Path(os.environ["RUNNER_TEMP"]).resolve() / "b04-i4-002"
    work.mkdir()
    ev = work / "evidence"
    ev.mkdir()
    fixture = work / "historical"
    fixture.mkdir()
    bundle = HERE / "historical-fixture.zip"
    assert sha(bundle) == ZIP_SHA
    with zipfile.ZipFile(bundle) as z:
        assert sorted(z.namelist()) == sorted([*HISTORICAL, "app-layout.txt"])
        z.extractall(fixture)
    for name, digest in HISTORICAL.items():
        assert sha(fixture / name) == digest, name
    slot = fixture / "treskal.nimv001"
    data = slot.read_bytes()
    size = int.from_bytes(data[8:12], "little")
    assert len(data) == 2099 and data[:8] == b"NIMV001\n"
    payload = data[12 + size:]
    assert len(payload) == 1528 and hashlib.sha256(payload).hexdigest() == PAYLOAD_SHA
    assert payload[:8] == b"CRPGSAVE" and int.from_bytes(payload[8:12], "little") == 3

    nim, core, gc, jc = [work / x for x in ("n", "c", "g", "j")]
    checkout(nim, "robdor80/Videojuego_Nimroel", CONSUMER, ["Game", "Tools", "ContentPacks", "Docs", ".github"])
    lock = json.loads((nim / "ContentPacks/treskal-villages/authoring/source-lock.json").read_text(encoding="utf-8"))
    parents = sorted({str(Path(x["path"]).parent).replace("\\", "/") for x in lock["sources"]})
    git(nim, "sparse-checkout", "add", *parents)
    for x in lock["sources"]:
        assert sha(nim / x["path"]) == x["sha256"], x["path"]
    require_checkout(nim, CONSUMER)
    checkout(core, "robdor80/CoreRPG", CORE)
    checkout(gc, "godotengine/godot-cpp", GODOTCPP)
    checkout(jc, "danielaparker/jsoncons", JSONCONS)
    pin_file = nim / "Game/BridgeCoreRPG/cmake/dependencies.cmake"
    pin_hash = sha(pin_file)
    assert PIN in pin_file.read_text(encoding="utf-8")
    cmd([sys.executable, "-B", "-m", "pip", "install", "-r", nim / "Tools/CoreRPG413/requirements.txt"], log=ev / "requirements.log")
    cmd([sys.executable, "-B", nim / "Tools/NIM07/stage_pack.py", "--core-root", core], cwd=nim, log=ev / "stage.log")
    source = nim / "Game/BridgeCoreRPG/native"
    project = nim / "Game/Host2D"
    build = work / "b"
    cmd(["cmake", "--version"], log=ev / "cmake-version.log")
    cmd(["cmake", "-S", source, "-B", build, "-G", "Visual Studio 17 2022", "-A", "x64",
         "-DFETCHCONTENT_SOURCE_DIR_CORERPG=" + str(core),
         "-DFETCHCONTENT_SOURCE_DIR_GODOTCPP=" + str(gc),
         "-DFETCHCONTENT_SOURCE_DIR_JSONCONS=" + str(jc)], log=ev / "configure.log")
    cmd(["cmake", "--build", build, "--config", "Release", "--parallel", "4", "--target", "nimroel_core"],
        log=ev / "build.log", timeout=3600)
    cache = build / "CMakeCache.txt"
    cache_text = cache.read_text(encoding="utf-8")
    for dep, path in (("CORERPG", core), ("GODOTCPP", gc), ("JSONCONS", jc)):
        m = re.search(r"(?m)^FETCHCONTENT_SOURCE_DIR_" + dep + r":PATH=(.*)$", cache_text)
        assert m and Path(m[1]).resolve() == path.resolve(), dep
    shutil.copyfile(cache, ev / "CMakeCache.txt")
    link = build / "nimroel.map"
    link_text = link.read_text(errors="replace")
    for symbol in ("ActionEngine", "Simulation", "Persistence", "ContextBuilder", "Visibility",
                   "ContentCatalog", "decode_content_pack_manifest", "decode_resource_definition"):
        assert symbol in link_text, symbol
    shutil.copyfile(link, ev / "link.map")
    dll = project / "native/bin/nimroel_core.windows.x86_64.dll"
    binary = dll.read_bytes()
    pe = int.from_bytes(binary[0x3c:0x40], "little")
    assert binary[:2] == b"MZ" and binary[pe:pe+4] == b"PE\0\0"
    assert int.from_bytes(binary[pe+4:pe+6], "little") == 0x8664
    shutil.copyfile(source / "host.gdextension.in", project / "native/core_rpg.gdextension")

    # Use the consumer's original pinned Godot download / digest verification.
    lab = load_module("native_lab", nim / "Tools/NIM06/native_lab.py")
    lab.EVIDENCE = ev
    lab.CACHE = work / "godot-cache"
    lab.CACHE.mkdir()
    home = work / "smoke-home"
    home.mkdir()
    os.environ.update(APPDATA=str(home), TEMP=str(home), TMP=str(home))
    godot = lab.godot()
    imported = cmd([godot, "--headless", "--editor", "--path", project, "--quit-after", "3600", "--max-fps", "30"],
                   cwd=project, log=ev / "godot-import.txt", timeout=180,
                   env={**os.environ, "NIM06_IMPORT_ONLY": "1"})
    assert "NIM06_EDITOR_IMPORT_OK" in imported and "ERROR:" not in imported
    smoke = report(cmd([godot, "--headless", "--path", project, "--script", "res://tests/nim06_smoke.gd"],
                       cwd=project, log=ev / "godot-smoke.txt", timeout=180), "NIM06_FUNCTIONAL_REPORT")
    assert smoke["checks"] == 129 and smoke["core_commit"] == PIN
    # The diagnostic literal is the production pin, not the effective Core.
    # Exact effective identity is independently checked by checkout, cache and link.
    shutil.copyfile(fixture / "b04_boundary.gd", project / "tests/b04_boundary.gd")
    replay = work / "replay"
    cmd([sys.executable, "-B", fixture / "replay_b04.py", "--godot", godot, "--base", project, "--doc", project,
         "--work", replay, "--fixtures", work / "unused-writers", "--historical", fixture],
        log=ev / "historical-replay.log", timeout=300)
    matrix = json.loads((replay / "v001-matrix.json").read_text(encoding="utf-8"))
    historical = matrix["readers"]["base-to-doc"]
    proof = historical["report"]
    witness = json.loads((fixture / "i4-witness.json").read_text(encoding="utf-8"))
    assert proof["ok"] is True and proof["checks"] == 97 and not proof["errors"]
    assert proof["proof"]["snapshot_sha256"] == PAYLOAD_SHA
    assert proof["proof"]["generation_context_sha256"] == witness["metadata"]["generation_context_sha256"]
    assert historical["backup_sha256"] == SLOT_SHA
    shutil.copyfile(replay / "v001-matrix.json", ev / "v001-matrix.json")
    shutil.copyfile(replay / "base-to-doc.log", ev / "base-to-doc.log")

    original = load_module("replay_b04", fixture / "replay_b04.py")
    boundary_home = work / "boundary-home"
    boundary_home.mkdir()
    boundary = original.run(godot, project, boundary_home, ev / "boundary.log", "boundary", slot)["report"]
    assert boundary["ok"] is True and boundary["results"] == EXPECTED_BOUNDARY and not boundary["errors"]
    for name, digest in HISTORICAL.items():
        assert sha(fixture / name) == digest, name
    assert sha(pin_file) == pin_hash
    for root, revision in ((nim, CONSUMER), (core, CORE), (gc, GODOTCPP), (jc, JSONCONS)):
        require_checkout(root, revision)
    summary = {"authorization": "NIMROEL-COMPAT-UD-03.03-I4-002", "status": "PASS_CI_B04_HISTORICAL_ONLY",
               "scope": "Windows x64 headless, focal; no production integration or physical device",
               "candidate": CORE, "consumer": CONSUMER, "production_pin": PIN,
               "godotcpp": GODOTCPP, "jsoncons": JSONCONS,
               "fixture_bundle_sha256": ZIP_SHA, "fixture_hashes": HISTORICAL,
               "slot_sha256": SLOT_SHA, "payload_sha256": PAYLOAD_SHA,
               "dll_sha256": sha(dll), "dll_bytes": len(binary),
               "cache_sha256": sha(cache), "link_map_sha256": sha(link),
               "bridge": smoke, "historical": historical, "boundary": boundary,
               "control": "I4-001 and #96 preserved; no new baseline DLL execution",
               "compiler": "GitHub-hosted Visual Studio 17 2022 Release x64; not MSI"}
    (ev / "evidence.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("B04_I4_002_PASS", CORE, flush=True)

if __name__ == "__main__":
    main()
