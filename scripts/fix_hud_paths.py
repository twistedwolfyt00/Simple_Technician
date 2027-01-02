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
    "pause_screen.json": {
        "namespace": "pause",
        "st_pause_config_button@common_toggles.light_text_toggle": {
            "size": (160, 22),
            "$toggle_name": "st_pause_adv_toggle",
            "$toggle_view_binding_name": "st_pause_adv_toggle",
            "$toggle_default_state": False,
            "$button_text": "st.config.advanced_title"
        },
        "st_pause_overlay": {
            "type": "panel",
            "controls": [
                {
                    "open_btn@pause.st_pause_config_button": {
                        "anchor_from": "bottom_left",
                        "anchor_to": "bottom_left",
                        "offset": (8, -8)
                    }
                },
                {
                    "adv_panel@st_common.advanced_config_panel": {
                        "anchor_from": "center",
                        "anchor_to": "center",
                        "bindings": [
                            {
                                "binding_type": "view",
                                "source_control_name": "st_pause_adv_toggle",
                                "source_property_name": "#toggle_state",
                                "target_property_name": "#visible"
                            }
                        ]
                    }
                }
            ]
        },
        "pause_screen_content": {
            "modifications": [
                {
                    "array_name": "controls",
                    "operation": "insert_back",
                    "value": [{"st_pause_overlay@pause.st_pause_overlay": {}}]
                }
            ]
        }
    },
    "chest_screen.json": {
        "namespace": "chest",
        "st_chest_bg": {
            "type": "image",
            "texture": "$st_panel_texture",
            "size": "$st_panel_size",
            "layer": 1
        },
        "small_chest_panel": {
            "$is_chest_screen": True,
            "$st_panel_texture": "textures/ui/containers/panel/small_chest",
            "$st_panel_size": (176, 166),
            "modifications": [
                {
                    "array_name": "controls",
                    "operation": "insert_front",
                    "value": [
                        {"st_bg@chest.st_chest_bg": {}},
                        {
                            "st_ql@common.ql_bg": {
                                "$ql_anchor_from": "top_right",
                                "$ql_anchor_to": "top_left",
                                "$ql_offset": (2, 4)
                            }
                        }
                    ]
                }
            ]
        },
        "large_chest_panel": {
            "$is_chest_screen": True,
            "$is_large_chest": True,
            "$st_panel_texture": "textures/ui/containers/panel/large_chest",
            "$st_panel_size": (176, 222),
            "modifications": [
                {
                    "array_name": "controls",
                    "operation": "insert_front",
                    "value": [
                        {"st_bg@chest.st_chest_bg": {}},
                        {
                            "st_ql@common.ql_bg": {
                                "$ql_anchor_from": "top_right",
                                "$ql_anchor_to": "top_left",
                                "$ql_offset": (2, 4)
                            }
                        }
                    ]
                }
            ]
        },
        "barrel_panel@chest.small_chest_panel": {
            "$st_panel_texture": "textures/ui/containers/panel/barrel"
        },
        "ender_chest_panel@chest.small_chest_panel": {
            "$st_panel_texture": "textures/ui/containers/panel/ender_chest"
        },
        "shulker_box_panel@chest.small_chest_panel": {
            "$st_panel_texture": "textures/ui/containers/panel/shulker"
        },
        "small_chest_panel_top_half/chest_label": {"color": (1.0, 1.0, 1.0)},
        "large_chest_panel_top_half/chest_label": {"color": (1.0, 1.0, 1.0)},
        "chest_grid_item@common.container_item": {"$item_collection_name": "container_items"}
    },
    "anvil_screen.json": {
        "namespace": "anvil",
        "st_anvil_bg": {
            "type": "image",
            "texture": "textures/ui/containers/panel/anvil",
            "size": (176, 166),
            "layer": 1
        },
        "anvil_panel": {
            "$show_close_button": False,
            "modifications": [
                {"control_name": "container_gamepad_helpers", "operation": "remove"},
                {
                    "array_name": "controls",
                    "operation": "insert_front",
                    "value": [{"st_bg@anvil.st_anvil_bg": {}}]
                }
            ]
        },
        "anvil_screen": {
            "$screen_bg_content": "common.screen_background",
            "$screen_background_alpha": 0.4
        }
    },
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
            "modifications": [
                {"control_name": "container_gamepad_helpers", "operation": "remove"},
                {
                    "array_name": "controls",
                    "operation": "insert_front",
                    "value": [{"st_bg@brewing_stand.st_brewing_bg": {}}]
                }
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
        }
    },
    "ui_template_tabs.json": {
        "namespace": "common_tabs",
        "pocket_tab_help_button": {"modifications": [{"control_name": "help_button", "operation": "remove"}]},
        "pocket_tab_close_and_help_button": {
            "size": ("100%", 34),
            "modifications": [{"control_name": "help_button", "operation": "remove"}]
        },
        "tab_close_and_help_button": {"modifications": [{"control_name": "help_button", "operation": "remove"}]}
    }
}

for sp in ["aventura", "modo_tecnico", "personalizado"]:
    for fname, data in UI_SCREENS_CONTENT.items():
        target_p = os.path.join(ROOT, "subpacks", sp, "ui", fname)
        os.makedirs(os.path.dirname(target_p), exist_ok=True)
        with open(target_p, "w", encoding="utf-8") as uf:
            json.dump(data, uf, indent=2, ensure_ascii=False)
            uf.write("\n")

    common_p = os.path.join(ROOT, "subpacks", sp, "ui", "ui_common.json")
    if os.path.exists(common_p):
        with open(common_p, "r", encoding="utf-8-sig") as cf:
            cdata = json.load(cf, strict=False)
        if "ql_bg" in cdata:
            cdata["ql_bg"]["anchor_from"] = "$ql_anchor_from"
            cdata["ql_bg"]["anchor_to"] = "$ql_anchor_to"
            cdata["ql_bg"]["$ql_anchor_from|default"] = "top_right"
            cdata["ql_bg"]["$ql_anchor_to|default"] = "top_left"
            cdata["ql_bg"]["$ql_offset|default"] = (2, 4)
        if "modes_toggle_base@common_toggles.light_content_toggle" in cdata:
            cdata["modes_toggle_base@common_toggles.light_content_toggle"]["focus_enabled"] = False
        cdata["dialog_background_hollow_3"] = {
            "type": "image",
            "texture": "textures/ui/containers/panel/crafting_inventory",
            "nineslice_size": 4
        }
        cdata["light_button_default"] = {
            "type": "image",
            "texture": "textures/ui/containers/buttons/quick_craft_button",
            "nineslice_size": 3
        }
        cdata["light_button_hover"] = {
            "type": "image",
            "texture": "textures/ui/containers/buttons/quick_craft_button_hover",
            "nineslice_size": 3
        }
        cdata["light_button_pressed"] = {
            "type": "image",
            "texture": "textures/ui/containers/buttons/quick_craft_button_pressed",
            "nineslice_size": 3
        }
        with open(common_p, "w", encoding="utf-8") as cf:
            json.dump(cdata, cf, indent=2, ensure_ascii=False)
            cf.write("\n")

desactivado_lang = os.path.join(ROOT, "subpacks", "desactivado", "texts", "en_US.lang")
os.makedirs(os.path.dirname(desactivado_lang), exist_ok=True)
if not os.path.exists(desactivado_lang) or os.path.getsize(desactivado_lang) == 0:
    with open(desactivado_lang, "w", encoding="utf-8") as dl:
        dl.write("pack.name=Simple Technician (Desactivado)\n")

print(f"Rutas reparadas, botones oscurecidos y pantallas corregidas.")
