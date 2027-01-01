import os
import json
import shutil

ROOT = "Simple_Technician"
TRASH = "basura"
SUBPACKS = ["desactivado", "aventura", "modo_tecnico", "modo_pvp", "personalizado"]
GITHUB_ITEMS = {
    ".git",
    ".github",
    "scripts",
    "basura",
    "Simple_Technician",
    "ESTRUCTURA DE Simple_Technician.txt",
    "ARCHIVOS_PENDIENTES.txt",
    "REPORTE_RESIDUOS.txt",
    "README.md"
}

os.makedirs(ROOT, exist_ok=True)
os.makedirs(TRASH, exist_ok=True)
for sp in SUBPACKS:
    os.makedirs(os.path.join(ROOT, "subpacks", sp), exist_ok=True)

for item in os.listdir("."):
    if item in GITHUB_ITEMS:
        continue
    src = os.path.join(".", item)
    dst = os.path.join(ROOT, item)
    if os.path.isdir(src):
        shutil.copytree(src, dst, dirs_exist_ok=True)
        shutil.rmtree(src)
    else:
        shutil.copy2(src, dst)
        os.remove(src)

SHARED_ASSETS = {"textures", "models", "font", "animations", "animation_controllers", "render_controllers"}
ALLOWED_ROOT = {"manifest.json", "pack_icon.png", "texts", "subpacks"} | SHARED_ASSETS

for item in os.listdir(ROOT):
    src = os.path.join(ROOT, item)
    if item in ALLOWED_ROOT:
        continue
    if item == "ui":
        for sp in ["aventura", "modo_tecnico", "personalizado"]:
            dst = os.path.join(ROOT, "subpacks", sp, "ui")
            shutil.copytree(src, dst, dirs_exist_ok=True)
        shutil.rmtree(src)
    else:
        dst_trash = os.path.join(TRASH, item)
        if os.path.exists(dst_trash):
            shutil.rmtree(dst_trash) if os.path.isdir(dst_trash) else os.remove(dst_trash)
        shutil.move(src, dst_trash)
for sp in ["aventura", "modo_tecnico", "personalizado"]:
    sp_dir = os.path.join(ROOT, "subpacks", sp)
    for asset_folder in SHARED_ASSETS:
        sp_asset = os.path.join(sp_dir, asset_folder)
        if os.path.exists(sp_asset):
            shutil.copytree(sp_asset, os.path.join(ROOT, asset_folder), dirs_exist_ok=True)
            shutil.rmtree(sp_asset)

pvp_dir = os.path.join(ROOT, "subpacks", "modo_pvp")
tech_dir = os.path.join(ROOT, "subpacks", "modo_tecnico")
pers_dir = os.path.join(ROOT, "subpacks", "personalizado")

for folder in ["animations", "animation_controllers", "attachables", "entity", "models", "render_controllers", "textures"]:
    src_pvp = os.path.join(pvp_dir, folder)
    if os.path.exists(src_pvp):
        shutil.copytree(src_pvp, os.path.join(pers_dir, folder), dirs_exist_ok=True)

tech_armor_stand = os.path.join(tech_dir, "entity", "armor_stand.entity.json")
if os.path.exists(tech_armor_stand):
    os.makedirs(os.path.join(pers_dir, "entity"), exist_ok=True)
    shutil.copy2(tech_armor_stand, os.path.join(pers_dir, "entity", "armor_stand.entity.json"))

BASE_FLIPBOOK = [
    {"flipbook_texture": "textures/blocks/fire_0", "atlas_tile": "fire_0", "ticks_per_frame": 2},
    {"flipbook_texture": "textures/blocks/fire_1", "atlas_tile": "fire_1", "ticks_per_frame": 2},
    {"flipbook_texture": "textures/blocks/soul_fire_0", "atlas_tile": "soul_fire_0", "ticks_per_frame": 2},
    {"flipbook_texture": "textures/blocks/soul_fire_1", "atlas_tile": "soul_fire_1", "ticks_per_frame": 2}
]

fb_path = os.path.join(ROOT, "textures", "flipbook_textures.json")
os.makedirs(os.path.dirname(fb_path), exist_ok=True)
with open(fb_path, "w", encoding="utf-8") as f:
    json.dump(BASE_FLIPBOOK, f, indent=2)

print("Arquitectura sin duplicados y modo personalizado completos.")
