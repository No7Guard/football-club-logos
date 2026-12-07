import json
from pathlib import Path
from urllib.parse import quote

# 如果脚本放在 logos/Spain - LaLiga 内，用 Path(__file__).parent
# 如果脚本放在仓库根目录，可改为 Path("logos/Spain - LaLiga")
target_dir = Path(__file__).parent
exts = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
base_url = "https://raw.githubusercontent.com/No7Guard/football-club-logos/master/logos/Spain%20-%20LaLiga"

items = []
for p in sorted(target_dir.iterdir()):
    if p.is_file() and p.suffix.lower() in exts:
        items.append({
            "name": p.stem,
            "file": p.name,
            "localPath": f"./{p.name}",
            "rawUrl": f"{base_url}/{quote(p.name)}",
        })

output_file = target_dir / "images.json"
output_file.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Generated {output_file} with {len(items)} images.")