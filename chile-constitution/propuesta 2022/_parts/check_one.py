"""Validate part1 + one other part in isolation: python _parts/check_one.py part3"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
name = sys.argv[1]
base = json.loads((HERE.parent / "propuesta-ethica.json").read_text(encoding="utf-8"))
els = json.loads((HERE / "part1.json").read_text(encoding="utf-8"))
els += json.loads((HERE / f"{name}.json").read_text(encoding="utf-8"))
base["elements"] = els
tmp = HERE.parent / f"_check_{name}.json"
tmp.write_text(json.dumps(base, ensure_ascii=False), encoding="utf-8")
try:
    r = subprocess.run([sys.executable, str(HERE.parent.parent.parent / "lyra" / "build_ethica.py"), str(tmp), "--check"])
finally:
    tmp.unlink()
sys.exit(r.returncode)
