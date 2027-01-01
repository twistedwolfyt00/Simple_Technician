import os
import shutil

ROOT = "Simple_Technician"
TRASH = "basura"
SUBPACKS = ["aventura", "modo_tecnico", "modo_pvp", "personalizado"]
GITHUB_ITEMS = {".git", ".github", "scripts", "basura", "Simple_Technician", "ESTRUCTURA DE Simple_Technician.txt", "README.md"}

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
            shutil.rmtree(dst_trash) if os.path.isdir(dst_trash) else os.remove(dst_trash)
        shutil.move(src, dst_trash)

OBSOLETE_FILES = [
    "ui/hud_modules/ore_viz.json",
    "textures/ui/hud_images/orviz_ic.png",
    "textures/ui/quick_loot_icon.png",
    "textures/ui/drop_all_icon.png",
    "textures/ui/drop_one_icon.png"
]

for sp in SUBPACKS:
    for rel_path in OBSOLETE_FILES:
        full_path = os.path.join(ROOT, "subpacks", sp, rel_path)
        if os.path.exists(full_path):
            trash_target = os.path.join(TRASH, f"{sp}_{os.path.basename(full_path)}")
            shutil.move(full_path, trash_target)

print("Proyecto organizado dentro de Simple_Technician/ y basura aislada en basura/.")
