import os

line = "Speed limit is 30. You're doing 52. I'm not dying in this car. Directions off."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
os.chmod(path, 0o644)
