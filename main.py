import os
parts = []
parts.append("Formula: [Name], [company]'s ")
parts.append("[leak: number+place] — [peer] fixed it, ")
parts.append("[metric] in [time]. Want the [minutes]-min teardown?\n")
parts.append("Example: Maya, Northwind loses 3 carts/hour ")
parts.append("at forced signup — Lumen cut drop-off 14% ")
parts.append("in 30 days. Want the 2-min teardown?")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(entry)
print(entry)
