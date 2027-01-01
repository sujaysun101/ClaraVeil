"""Validate every JSON fixture parses and is non-empty."""
import json,sys
from pathlib import Path
def check_fixtures(root):
    problems=[]
    for path in sorted(Path(root).rglob("*.json")):
        try: data=json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc: problems.append("%s: invalid JSON (%s)"%(path,exc)); continue
        if data in (None,{},[]): problems.append("%s: empty fixture"%path)
    return problems
if __name__=="__main__":
    root=sys.argv[1] if len(sys.argv)>1 else "fixtures"
    problems=check_fixtures(root)
    for p in problems: print(p)
    print("checked %s: %d problem(s)"%(root,len(problems)))
    sys.exit(1 if problems else 0)
