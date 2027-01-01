import os
import re
import json

ROOT = "Simple_Technician"

REPLACEMENTS = {
    "textures/ui/.texture_assets/.bossbar/": "textures/ui/boss/",
    "textures/ui/.texture_assets/.hud_images/": "textures/ui/hud_images/",
    "textures/ui/.texture_assets/.custom_hotbars/": "textures/ui/custom_hotbars/",
    "textures/ui/.texture_assets/.custom_selected_hotbar/": "textures/ui/custom_selected_hotbar/",
    "textures/ui/brewing_guide/ii": "textures/items/potion_bottle_drinkable"
}

def strip_json_comments(text):
    pattern = r'(".*?"|\'.*?\')|(/\*.*?\*/|//[^\r\n]*)'
    regex = re.compile(pattern, re.MULTILINE | re.DOTALL)
    def _replacer(match):
        if match.group(2) is not None:
            return ""
        return match.group(1)
    cleaned = regex.sub(_replacer, text)
    cleaned = re.sub(r",\s*([}\]])", r"\1", cleaned)
    return cleaned

fixed_count = 0

for root_dir, _, files in os.walk(ROOT):
    for f in files:
        if not f.endswith(".json"):
            continue
        path = os.path.join(root_dir, f)
        with open(path, "r", encoding="utf-8-sig", errors="ignore") as file:
            raw = file.read()
        if not raw.strip():
            continue

        updated = strip_json_comments(raw)
        for old, new in REPLACEMENTS.items():
            updated = updated.replace(old, new)

        try:
            parsed = json.loads(updated)
            formatted = json.dumps(parsed, indent=2, ensure_ascii=False)
            if formatted != raw.strip():
                with open(path, "w", encoding="utf-8") as file:
                    file.write(formatted + "\n")
                fixed_count += 1
        except Exception:
            if updated != raw:
                with open(path, "w", encoding="utf-8") as file:
                    file.write(updated)
                fixed_count += 1

desactivado_lang = os.path.join(ROOT, "subpacks", "desactivado", "texts", "en_US.lang")
os.makedirs(os.path.dirname(desactivado_lang), exist_ok=True)
if not os.path.exists(desactivado_lang) or os.path.getsize(desactivado_lang) == 0:
    with open(desactivado_lang, "w", encoding="utf-8") as dl:
        dl.write("pack.name=Simple Technician (Desactivado)\n")

print(f"Rutas y sintaxis JSON reparadas en {fixed_count} archivos.")
