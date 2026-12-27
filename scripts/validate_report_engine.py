#!/usr/bin/env python3
"""Validate canonical engine manifest and run extracted selftest."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,sys,tempfile,zipfile,subprocess
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument("--version",required=True);p.add_argument("--structure-only",action="store_true");a=p.parse_args()
v=a.version.removeprefix("v")
with tempfile.TemporaryDirectory() as td:
    dest=Path(td)
    with zipfile.ZipFile(ROOT/"dist"/f"security-reviewer-engine-{v}.zip") as z:
        manifest=json.loads(z.read("engine-package.json"))
        assert manifest["engine_id"]=="security-reviewer" and manifest["version"]==v
        assert set(z.namelist())==set(manifest["files"])|{"engine-package.json"}
        for name,digest in manifest["files"].items():
            rel=PurePosixPath(name)
            assert not rel.is_absolute() and ".." not in rel.parts and "\\" not in name
            assert hashlib.sha256(z.read(name)).hexdigest()==digest,name
        assert set(manifest["required_files"])<=set(manifest["files"])
        z.extractall(dest)
    if not a.structure_only:
        subprocess.run([sys.executable,str(dest/manifest["entrypoint"]),"--require-pdf"],cwd=dest,check=True)
print("REPORT ENGINE VALIDATION PASS")
