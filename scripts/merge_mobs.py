import os
import re
import sys
import json

BAKU_DIR = "BakuJavaHi/entity"
TOTAL_DIR = "TotalUtili/entity"
OUT_DIRS = [
    "Simple_Technician/subpacks/modo_pvp/entity",
    "Simple_Technician/subpacks/modo_tecnico/entity"
]

def load_clean_json(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"//.*", "", text)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    text = re.sub(r",\s*([}\]])", r"\1", text)
    return json.loads(text)

for out_dir in OUT_DIRS:
    os.makedirs(out_dir, exist_ok=True)

if not os.path.exists(BAKU_DIR) or not os.path.exists(TOTAL_DIR):
    print("Aviso: Carpetas base BakuJavaHi/entity o TotalUtili/entity no encontradas. Saltando fusion de mobs.")
    sys.exit(0)

for filename in os.listdir(BAKU_DIR):
    if not filename.endswith(".entity.json") or filename == "player.entity.json":
        continue
    baku_path = os.path.join(BAKU_DIR, filename)
    total_path = os.path.join(TOTAL_DIR, filename)
    if not os.path.exists(total_path):
        continue

    baku_data = load_clean_json(baku_path)
    total_data = load_clean_json(total_path)
    baku_desc = baku_data["minecraft:client_entity"]["description"]
    total_desc = total_data["minecraft:client_entity"]["description"]

    total_desc.setdefault("materials", {})["hpi_text"] = "entity_alphatest"
    total_desc.setdefault("materials", {})["emissive"] = "entity_alphatest"
    total_desc.setdefault("textures", {}).update(baku_desc.get("textures", {}))
    total_desc.setdefault("geometry", {}).update(baku_desc.get("geometry", {}))
    total_desc.setdefault("animations", {}).update(baku_desc.get("animations", {}))

    pre_anim = total_desc.setdefault("scripts", {}).setdefault("pre_animation", [])
    for i, line in enumerate(pre_anim):
        if "variable.hpi_recent" in line:
            pre_anim[i] = "variable.hpi_recent = (query.life_time - variable.hpi_hit) < 3.0;"

    anim_list = total_desc["scripts"].setdefault("animate", [])
    if "baku_baby_scale" in baku_desc.get("animations", {}) and "baku_baby_scale" not in anim_list:
        anim_list.append("baku_baby_scale")

    rc_list = total_desc.setdefault("render_controllers", [])
    hitbox_rc = {"controller.render.baku_hitbox": "!query.is_invisible && !query.is_in_ui"}
    if hitbox_rc not in rc_list:
        rc_list.append(hitbox_rc)

    for out_dir in OUT_DIRS:
        out_path = os.path.join(out_dir, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(total_data, f, indent=2, ensure_ascii=False)

print("Entidades fusionadas correctamente.")
