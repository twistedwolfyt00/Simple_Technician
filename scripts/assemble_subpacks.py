import os
import json
import zlib
import struct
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

ZEN_UI_FILES = {
    "background_panel.png", "button_border.png", "button_border_hover.png",
    "button_border_pressed.png", "cell_image.png", "cell_image_invert.png",
    "crafting_grid_background.png", "crafting_grid_background_opaque.png",
    "dark_bg.png", "dialog_background.png", "dialog_background_opaque.png",
    "header_bar.png", "hotbar_slot.png", "inventory_background.png",
    "inventory_slot.png", "panel_outline.png", "recipe_back_panel.png",
    "recipe_book_dark_button.png", "recipe_book_dark_button_pressed.png",
    "recipe_book_light_button.png", "recipe_book_light_button_pressed.png",
    "scroller_left_track.png", "scroller_right_track.png", "scroller_track.png",
    "scroller_track_inventory.png", "scroller_track_recipe.png", "slots_bg.png",
    "spyglass_scope.png", "toolbar_background.png"
}

root_ui_tex = os.path.join(ROOT, "textures", "ui")
for zf in ZEN_UI_FILES:
    zpath = os.path.join(root_ui_tex, zf)
    if os.path.exists(zpath):
        os.remove(zpath)
def make_transparent_png(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = b"\x00\x00\x00\x00\x00"
    compressed = zlib.compress(raw)
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xffffffff)
    ihdr = struct.pack("!IIBBBBB", 1, 1, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", compressed) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

make_transparent_png(os.path.join(ROOT, "textures", "ui", "null.png"))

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

print("Texturas ZenXvedaUl aisladas de la raiz y null.png generado.")
