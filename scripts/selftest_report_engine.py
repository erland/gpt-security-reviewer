#!/usr/bin/env python3
"""Exercise standalone report engine and reject invalid evidence."""
from pathlib import Path
import copy,json,subprocess,sys,tempfile,shutil,argparse
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument("--require-pdf",action="store_true")
args=parser.parse_args()
pdf=bool(shutil.which("libreoffice") or shutil.which("soffice"))
if args.require_pdf and not pdf:
    raise SystemExit("LibreOffice required")
formats="markdown,word,pdf" if pdf else "markdown,word"
suffixes=("md","docx","pdf") if pdf else ("md","docx")
fixture=json.loads((ROOT/"tests/fixtures/report-standard-example.json").read_text(encoding="utf-8"))
runner=ROOT/"scripts/deliver_report.py"
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp)
    valid=root/"valid.json"
    valid.write_text(json.dumps(fixture,ensure_ascii=False),encoding="utf-8")
    out=root/"output"
    result=subprocess.run([sys.executable,str(runner),str(valid),"--mode","standard",
                           "--formats",formats,"--output-dir",str(out)],
                          cwd=root,capture_output=True,text=True,timeout=90)
    if result.returncode:
        raise SystemExit("Packaged report pipeline failed: "+(result.stderr or result.stdout)[-1600:])
    for suffix in suffixes:
        found=list(out.glob("*."+suffix))
        if not found or any(p.stat().st_size==0 for p in found):
            raise SystemExit(f"Missing rendered {suffix}")
    invalid_schema=copy.deepcopy(fixture)
    invalid_schema["metadata"]["review_mode"]="invalid-mode"
    schema_path=root/"invalid-schema.json"
    schema_path.write_text(json.dumps(invalid_schema,ensure_ascii=False),encoding="utf-8")
    schema_output=root/"schema-rejected"
    schema_run=subprocess.run([sys.executable,str(runner),str(schema_path),"--mode","standard","--formats","markdown","--output-dir",str(schema_output)],cwd=root,capture_output=True,text=True,timeout=30)
    if schema_run.returncode==0 or schema_output.exists():
        raise SystemExit("Invalid report schema created output or passed gate")
    bad=copy.deepcopy(fixture)
    for control in bad["review_process"]["control_matrix"]:
        if control["status"]=="reviewed":
            control.pop("evidence_refs",None)
    invalid=root/"invalid.json"
    invalid.write_text(json.dumps(bad,ensure_ascii=False),encoding="utf-8")
    rejected=subprocess.run([sys.executable,str(runner),str(invalid),"--mode","standard",
                             "--formats","markdown","--output-dir",str(root/"rejected")],
                            cwd=root,capture_output=True,text=True,timeout=30)
    if rejected.returncode==0 or list((root/"rejected").glob("*.md")):
        raise SystemExit("Invalid reviewed controls passed integrity gate")
print("REPORT ENGINE PASS: "+formats+"; invalid schema and coverage rejected")
