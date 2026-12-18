import re, sys, csv

log = sys.argv[1]
out = sys.argv[2]
rows, solved = [], None
with open(log, errors="ignore") as f:
    for line in f:
        m = re.search(r"Solved (\d+)/(\d+)", line)
        if m:
            solved = (int(m.group(1)), int(m.group(2)))
        w = re.search(r"Wrote eval-episodes-(.+)-(\d+)\.pkl", line)
        if w:
            domain, it = w.group(1), int(w.group(2))
            if solved:
                rows.append((it, domain, solved[0], solved[1], round(100 * solved[0] / solved[1])))
            else:
                rows.append((it, domain, "", "", ""))
            solved = None  # reset so a missing line is not mis-paired

rows.sort()
with open(out, "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["iteration", "domain", "solved", "total", "percent"])
    wr.writerows(rows)
print(f"wrote {len(rows)} rows to {out}")
