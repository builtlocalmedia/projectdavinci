"""Check reading layout independently of schema and inventory validation."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def check():
    total = 0
    for course in read("catalog.json")["courses"]:
        manifest = read(course["manifest"])
        for lesson in manifest["lessons"]:
            path = ROOT / lesson["markdown"]
            body = path.read_text(encoding="utf-8")
            if body.count("\n## Resources\n") != 1:
                raise ValueError(f"Expected one Resources footer in {path}")
            teaching, credits = body.split("\n## Resources\n")
            if re.search(r"https?://|^(?:Selected from |Related to |See also|## Further reading)|\(see ", teaching, re.I | re.M):
                raise ValueError(f"Inline citation or cross-reference in {path}")
            if not credits.strip() or re.search(r"^# ", credits, re.M):
                raise ValueError(f"Invalid footer in {path}")
            if "oldid=" in credits and ("Wikipedia contributors" not in credits or "creativecommons.org/licenses/by-sa/4.0/" not in credits):
                raise ValueError(f"Check attribution in {path}")
            total += 1
    print(f"PASS {total} reading layouts")

if __name__ == "__main__":
    check()
