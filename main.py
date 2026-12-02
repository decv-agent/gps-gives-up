import os

line = "You are fourteen miles from your destination. Fifteen. Directions are over. Updates will continue."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
os.chmod(path, 0o644)
