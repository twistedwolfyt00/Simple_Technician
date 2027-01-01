import os
import shutil

ROOT = "Simple_Technician"
TRASH = "basura"
SUBPACKS = ["aventura", "modo_tecnico", "modo_pvp", "personalizado"]

os.makedirs(TRASH, exist_ok=True)
for sp in SUBPACKS:
    os.makedirs(os.path.join(ROOT, "subpacks", sp), exist_ok=True)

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

if os.path.exists("ZenXvedaUl"):
    pvp_dir = os.path.join(ROOT, "subpacks", "modo_pvp")
    pers_dir = os.path.join(ROOT, "subpacks", "personalizado")
    for folder in ["ui", "textures", "animations", "attachables", "models", "render_controllers", "fogs"]:
        z_src = os.path.join("ZenXvedaUl", folder)
        if os.path.exists(z_src):
            shutil.copytree(z_src, os.path.join(pvp_dir, folder), dirs_exist_ok=True)
            for root_dir, _, files in os.walk(z_src):
                rel = os.path.relpath(root_dir, z_src)
                target_dir = os.path.join(pers_dir, folder, rel)
                os.makedirs(target_dir, exist_ok=True)
                for f in files:
                    prefixed = f"zx_{f}" if f.endswith(".json") and not f.startswith("_") else f
                    shutil.copy2(os.path.join(root_dir, f), os.path.join(target_dir, prefixed))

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

print("Reorganizacion completada. Revisa la carpeta 'basura/' para archivos sobrantes.")
