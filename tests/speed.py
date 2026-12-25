# CPU time of each program on a few of the public jq benchmarks. Best of three.
import json, os, resource, subprocess, sys, time

CASES = [
    ("empty", "-n", "empty", None),
    ("reduce", "-n", "reduce range(1000000) as $i (0; . + $i)", None),
    ("range-each", "-n", "[range(1000000)] | length", None),
    ("cumsum", "-n", "[foreach range(300000) as $i (0; . + $i)] | length", None),
    ("fib", "-n", "def f: if . < 2 then . else (. - 1 | f) + (. - 2 | f) end; 24 | f", None),
    ("ack", "-n", "def a($m; $n): if $m == 0 then $n + 1 elif $n == 0 then a($m - 1; 1) else a($m - 1; a($m; $n - 1)) end; a(2; 200)", None),
    ("until", "-n", "0 | until(. >= 500000; . + 1)", None),
    ("last", "-n", "last(range(1000000))", None),
    ("sort", "-n", "[range(200000) | -.] | sort | length", None),
    ("group-by", "-n", "[range(200000) | . % 1000] | group_by(.) | length", None),
    ("try", "-n", "[range(200000) | try error(.) catch .] | length", None),
    ("kv", "-n", "[range(100000) | {(tostring): .}] | add | length", None),
    ("id", "-c", ".", "records"),
    ("select", "-c", "select(.status >= 400) | {id, path: .req.path, ms}", "records"),
    ("field", "-c", ".req.path", "records"),
    ("sum", "-c", "[.items[].price] | add", "records"),
]

def cpu(cmd, stdin):
    best, out = None, b""
    for _ in range(3):
        a = resource.getrusage(resource.RUSAGE_CHILDREN)
        p = subprocess.run(cmd, stdin=stdin and open(stdin, "rb"), capture_output=True, timeout=60)
        b = resource.getrusage(resource.RUSAGE_CHILDREN)
        t = b.ru_utime + b.ru_stime - a.ru_utime - a.ru_stime
        best, out = (t if best is None else min(best, t)), p.stdout
        if p.returncode: return None, p.stderr[-100:]
    return best, out

if not os.path.exists("/tmp/records.json"):
    with open("/tmp/records.json", "w") as f:
        for i in range(120000):
            f.write(json.dumps({"id": i, "status": 200 + (i * 7919) % 400, "ms": (i * 31 % 977) / 8, "ok": i % 3 == 0, "req": {"method": "GET", "path": f"/api/v1/things/{i % 991}", "agent": "Mozilla/5.0 \"x\" é"}, "items": [{"sku": f"s{j}", "price": j * 1.25 + i % 10} for j in range(3)]}, ensure_ascii=False) + "\n")
progs = {}
for a in sys.argv[1:]:
    name, cmd = a.split("=", 1)
    progs[name] = cmd.split()
print(f"{'':11s}" + "".join(f"{n:>12s}" for n in progs))
logs = {n: [] for n in progs}
import math
for name, flag, q, data in CASES:
    row, first = "", None
    for n, cmd in progs.items():
        try: t, out = cpu(cmd + [flag, q], data and "/tmp/records.json")
        except subprocess.TimeoutExpired: t, out = None, b"timeout"
        norm = out
        if first is None: first = norm
        row += f"{'fail' if t is None else f'{t*1000:.0f}' + ('' if norm == first else '*'):>12s}"
        if t: logs[n].append(math.log(t))
        else: logs[n].append(math.log(60))
    print(f"{name:11s}{row}", flush=True)
print(f"{'geomean':11s}" + "".join(f"{math.exp(sum(v)/len(v))*1000:12.1f}" for v in logs.values()), " ms;  * = output differs from the first program")
