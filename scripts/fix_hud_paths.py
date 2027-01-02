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
            parsed = json.loads(updated, strict=False)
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

UI_SCREENS_CONTENT = {
    "brewing_stand_screen.json": {
        "namespace": "brewing_stand",
        "st_brewing_bg": {
            "type": "image",
            "texture": "textures/ui/containers/panel/brewing_stand",
            "size": (176, 166),
            "layer": 1
        },
        "brewing_stand_panel": {
            "$show_close_button": False,
            "type": "stack_panel",
            "orientation": "horizontal",
            "size": ("default", 166),
            "modifications": [
                {"control_name": "container_gamepad_helpers", "operation": "remove"},
                {"control_name": "selected_item_details_factory", "operation": "remove"},
                {"control_name": "item_lock_notification_factory", "operation": "remove"},
                {"control_name": "flying_item_renderer", "operation": "remove"},
                {
                    "array_name": "controls",
                    "operation": "insert_front",
                    "value": [
                        {"brewing_guide_panel@totalutility:brewing_guide.brewing_guide_panel": {}},
                        {"brewing_guide_center_fold@ryCGE:common.center_fold": {}},
                        {"st_bg@brewing_stand.st_brewing_bg": {}}
                    ]
                },
                {
                    "array_name": "controls",
                    "operation": "insert_back",
                    "value": [
                        {"brewing_guide_toolbar_anchor@ryCGE:common.toolbar_anchor": {}}
                    ]
                }
            ]
        },
        "brewing_stand_with_guide": {
            "type": "panel",
            "controls": [
                {"container_gamepad_helpers@common.container_gamepad_helpers": {}},
                {"selected_item_details_factory@common.selected_item_details_factory": {}},
                {"item_lock_notification_factory@common.item_lock_notification_factory": {}},
                {"brewing_stand_panel@brewing_stand.brewing_stand_panel": {}},
                {"flying_item_renderer@common.flying_item_renderer": {"layer": 15}}
            ]
        },
        "brewing_stand_screen": {
            "$screen_content": "brewing_stand.brewing_stand_with_guide",
            "$screen_bg_content": "common.screen_background",
            "$screen_background_alpha": 0.4,
            "modifications": [
                {"array_name": "variables", "operation": "remove", "where": {"requires": "$desktop_screen"}},
                {"array_name": "variables", "operation": "remove", "where": {"requires": "$pocket_screen"}}
            ]
        }
    },
    "smithing_table_2_screen.json": {
        "namespace": "smithing_table_2",
        "st_smithing_bg": {
            "type": "image",
            "texture": "textures/ui/containers/panel/smithing_table",
            "size": (176, 166),
            "layer": 1
        },
        "smithing_table_panel": {
            "modifications": [
                {
                    "array_name": "controls",
                    "operation": "insert_front",
                    "value": [{"st_bg@smithing_table_2.st_smithing_bg": {}}]
                }
            ]
        },
        "toolbar_panel/toolbar_background/toolbar_stack_panel/help_button_panel": {
            "modifications": [{"control_name": "help_button", "operation": "remove"}]
        }
    },
    "ui_template_tabs.json": {
        "namespace": "common_tabs",
        "pocket_tab_help_button": {
            "modifications": [{"control_name": "help_button", "operation": "remove"}]
        },
        "pocket_tab_close_and_help_button": {
            "size": ("100%", 34),
            "modifications": [{"control_name": "help_button", "operation": "remove"}]
        },
        "tab_close_and_help_button": {
            "modifications": [{"control_name": "help_button", "operation": "remove"}]
        }
    }
}

for sp in ["aventura", "modo_tecnico", "personalizado"]:
    for fname, data in UI_SCREENS_CONTENT.items():
        target_p = os.path.join(ROOT, "subpacks", sp, "ui", fname)
        os.makedirs(os.path.dirname(target_p), exist_ok=True)
        with open(target_p, "w", encoding="utf-8") as uf:
            json.dump(data, uf, indent=2, ensure_ascii=False)
            uf.write("\n")

desactivado_lang = os.path.join(ROOT, "subpacks", "desactivado", "texts", "en_US.lang")
os.makedirs(os.path.dirname(desactivado_lang), exist_ok=True)
if not os.path.exists(desactivado_lang) or os.path.getsize(desactivado_lang) == 0:
    with open(desactivado_lang, "w", encoding="utf-8") as dl:
        dl.write("pack.name=Simple Technician (Desactivado)\n")

print(f"Rutas reparadas en {fixed_count} archivos y 9 pantallas de mesas completadas.")
