import os
import json
import shutil

ROOT = "Simple_Technician"
TRASH = "basura"
SUBPACKS = ["aventura", "modo_tecnico", "modo_pvp", "personalizado"]
GITHUB_ITEMS = {
    ".git",
    ".github",
    "scripts",
    "basura",
    "Simple_Technician",
    "ESTRUCTURA DE Simple_Technician.txt",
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

ALLOWED_ROOT = {"manifest.json", "pack_icon.png", "texts", "subpacks"}

for item in os.listdir(ROOT):
    src = os.path.join(ROOT, item)
    if item in ALLOWED_ROOT:
        continue
    if item in {"ui", "textures", "font"}:
        for sp in ["aventura", "modo_tecnico", "personalizado"]:
            dst = os.path.join(ROOT, "subpacks", sp, item)
            shutil.copytree(src, dst, dirs_exist_ok=True)
        shutil.rmtree(src)
    else:
        dst_trash = os.path.join(TRASH, item)
        if os.path.exists(dst_trash):
            if os.path.isdir(dst_trash):
                shutil.rmtree(dst_trash)
            else:
                os.remove(dst_trash)
        shutil.move(src, dst_trash)

BASE_FLIPBOOK = [
    {"flipbook_texture": "textures/blocks/fire_0", "atlas_tile": "fire_0", "ticks_per_frame": 2},
    {"flipbook_texture": "textures/blocks/fire_1", "atlas_tile": "fire_1", "ticks_per_frame": 2},
    {"flipbook_texture": "textures/blocks/soul_fire_0", "atlas_tile": "soul_fire_0", "ticks_per_frame": 2},
    {"flipbook_texture": "textures/blocks/soul_fire_1", "atlas_tile": "soul_fire_1", "ticks_per_frame": 2}
]

for sp in ["aventura", "modo_tecnico", "personalizado"]:
    fb_path = os.path.join(ROOT, "subpacks", sp, "textures", "flipbook_textures.json")
    os.makedirs(os.path.dirname(fb_path), exist_ok=True)
    with open(fb_path, "w", encoding="utf-8") as f:
        json.dump(BASE_FLIPBOOK, f, indent=2)

for root_dir, _, files in os.walk(ROOT):
    for f in files:
        if f.endswith(".json"):
            full_p = os.path.join(root_dir, f)
            with open(full_p, "r", encoding="utf-8") as check_f:
                content = check_f.read().strip()
            if not content:
                with open(full_p, "w", encoding="utf-8") as empty_f:
                    empty_f.write("{}\n")

print("Proyecto organizado, flipbooks reparados y JSON vacios inicializados.")
