import os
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

for root_dir, _, files in os.walk(ROOT):
    for f in files:
        if f.endswith(".json"):
            full_p = os.path.join(root_dir, f)
            if os.path.getsize(full_p) == 0:
                with open(full_p, "w", encoding="utf-8") as empty_f:
                    empty_f.write("{}\n")

print("Proyecto organizado y archivos JSON vacios inicializados.")
