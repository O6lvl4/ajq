# Runs every case through a reference jq and through aljq, and compares output and exit code.
import subprocess, sys

def answer(cmd, query, text):
    p = subprocess.run(cmd + ["-c", query], input=text.encode(), capture_output=True, timeout=30)
    return p.stdout.decode("utf-8", "replace"), p.returncode, p.stderr.decode("utf-8", "replace").strip()

reference, *mine = sys.argv[1:]
good = bad = 0
for line in open("tests/cases.txt", encoding="utf-8"):
    query, text = line.rstrip("\n").split("\t")
    want = answer([reference], query, text)
    try:
        got = answer(mine, query, text)
    except subprocess.TimeoutExpired:
        got = ("", "timeout", "")
    if want[:2] == got[:2]:
        good += 1
    else:
        bad += 1
        print(f"✗ {query}   on {text}\n    want {want[1]} {want[0]!r:.200} {want[2]:.120}\n    got  {got[1]} {got[0]!r:.200} {got[2]:.200}")
print(f"{good} agree, {bad} differ")
