import os

ITEM_INFO_TEXTS = "ItemInfo+v/Item Info+ v1.17/texts"
OUT_TEXTS = "Simple_Technician/texts"
os.makedirs(OUT_TEXTS, exist_ok=True)

TRANSLATIONS = {
    "es_ES": {
        "master_title": "Configuración Maestra (Subpacks)",
        "master_desc": "Usa el selector de subpacks arriba para elegir: Desactivado, Aventura, PvP, Técnico o Personalizado.",
        "adv_title": "Configuración Avanzada (Personalizado)",
        "aesthetic": "Estética de Mundo (Ultramarin)",
        "bossbar": "Barra de Jefe Mejorada",
        "guides": "Guías de Mesas y Yunque",
        "quick_loot": "Botones Rápidos en Cofres",
        "redstone": "Redstone y Bloques Direccionales",
        "be_tech": "Proyecciones 3D (Armor Stand)",
        "hitboxes": "Hitboxes 3D + Vida sobre Mobs",
        "lightlevel": "Indicador de Nivel de Luz",
        "nofog": "Visión Clara sin Niebla"
    },
    "es_MX": {
        "master_title": "Configuración Maestra (Subpacks)",
        "master_desc": "Usa el selector de subpacks arriba para elegir: Desactivado, Aventura, PvP, Técnico o Personalizado.",
        "adv_title": "Configuración Avanzada (Personalizado)",
        "aesthetic": "Estética de Mundo (Ultramarin)",
        "bossbar": "Barra de Jefe Mejorada",
        "guides": "Guías de Mesas y Yunque",
        "quick_loot": "Botones Rápidos en Cofres",
        "redstone": "Redstone y Bloques Direccionales",
        "be_tech": "Proyecciones 3D (Armor Stand)",
        "hitboxes": "Hitboxes 3D + Vida sobre Mobs",
        "lightlevel": "Indicador de Nivel de Luz",
        "nofog": "Visión Clara sin Niebla"
    },
    "en_US": {
        "master_title": "Master Configuration (Subpacks)",
        "master_desc": "Use the subpack slider above to select: Disabled, Adventure, PvP, Technical or Custom.",
        "adv_title": "Advanced Configuration (Custom Mode)",
        "aesthetic": "World Aesthetics (Ultramarin)",
        "bossbar": "Enhanced Boss Bar",
        "guides": "Crafting & Anvil Guides",
        "quick_loot": "Chest Quick Loot Buttons",
        "redstone": "Directional Redstone Blocks",
        "be_tech": "3D Technical Projections (Armor Stand)",
        "hitboxes": "3D Hitboxes + Mob Health",
        "lightlevel": "Floor Light Level Indicator",
        "nofog": "Clear Vision (No Fog)"
    },
    "pt_BR": {
        "master_title": "Configuração Mestra (Subpacks)",
        "master_desc": "Use o seletor acima para escolher: Desativado, Aventura, PvP, Técnico ou Personalizado.",
        "adv_title": "Configuração Avançada (Personalizado)",
        "aesthetic": "Estética de Mundo (Ultramarin)",
        "bossbar": "Barra de Chefe Melhorada",
        "guides": "Guias de Bancadas e Bigorna",
        "quick_loot": "Botões Rápidos em Baús",
        "redstone": "Redstone e Blocos Direcionais",
        "be_tech": "Projeções 3D (Suporte de Armadura)",
        "hitboxes": "Hitboxes 3D + Vida dos Mobs",
        "lightlevel": "Indicador de Nível de Luz",
        "nofog": "Visão Clara sem Neblina"
    },
    "fr_FR": {
        "master_title": "Configuration Principale (Subpacks)",
        "master_desc": "Utilisez le curseur ci-dessus : Désactivé, Aventure, PvP, Technique ou Personnalisé.",
        "adv_title": "Configuration Avancée (Personnalisé)",
        "aesthetic": "Esthétique du Monde (Ultramarin)",
        "bossbar": "Barre de Boss Améliorée",
        "guides": "Guides d'Établis et Enclume",
        "quick_loot": "Boutons Rapides des Coffres",
        "redstone": "Redstone et Blocs Directionnels",
        "be_tech": "Projections 3D (Porte-Armure)",
        "hitboxes": "Hitboxes 3D + Vie des Mobs",
        "lightlevel": "Indicateur de Niveau de Lumière",
        "nofog": "Vision Claire sans Brouillard"
    },
    "de_DE": {
        "master_title": "Hauptkonfiguration (Subpacks)",
        "master_desc": "Wähle oben einen Modus: Deaktiviert, Abenteuer, PvP, Technik oder Benutzerdefiniert.",
        "adv_title": "Erweiterte Konfiguration (Benutzerdefiniert)",
        "aesthetic": "Welt-Ästhetik (Ultramarin)",
        "bossbar": "Verbesserte Boss-Leiste",
        "guides": "Werkbank- & Amboss-Hilfen",
        "quick_loot": "Schnell-Loot-Tasten in Truhen",
        "redstone": "Richtungs-Redstone-Blöcke",
        "be_tech": "3D-Projektionen (Rüstungsständer)",
        "hitboxes": "3D-Hitboxen + Mob-Leben",
        "lightlevel": "Lichtlevel-Anzeige am Boden",
        "nofog": "Klare Sicht ohne Nebel"
    },
    "it_IT": {
        "master_title": "Configurazione Principale (Subpacks)",
        "master_desc": "Usa il selettore sopra per scegliere: Disattivato, Avventura, PvP, Tecnico o Personalizzato.",
        "adv_title": "Configurazione Avanzata (Personalizzato)",
        "aesthetic": "Estetica del Mondo (Ultramarin)",
        "bossbar": "Barra Boss Migliorata",
        "guides": "Guide Banchi e Incudine",
        "quick_loot": "Pulsanti Rapidi Bauli",
        "redstone": "Redstone e Blocchi Direzionali",
        "be_tech": "Proiezioni 3D (Supporto Armatura)",
        "hitboxes": "Hitbox 3D + Vita dei Mob",
        "lightlevel": "Indicatore Livello Luce",
        "nofog": "Visione Chiara senza Nebbia"
    },
    "ru_RU": {
        "master_title": "Основная настройка (Субпаки)",
        "master_desc": "Выберите режим выше: Отключено, Приключение, PvP, Технический или Свой.",
        "adv_title": "Расширенная настройка (Свой режим)",
        "aesthetic": "Эстетика мира (Ultramarin)",
        "bossbar": "Улучшенная полоса босса",
        "guides": "Гайды верстаков и наковальни",
        "quick_loot": "Быстрые кнопки в сундуках",
        "redstone": "Направленный редстоун",
        "be_tech": "3D-проекции (Стойка для брони)",
        "hitboxes": "3D-хитбоксы + Здоровье мобов",
        "lightlevel": "Индикатор уровня освещения",
        "nofog": "Чистый обзор без тумана"
    }
}

for lang, t in TRANSLATIONS.items():
    lines = []
    src_file = os.path.join(ITEM_INFO_TEXTS, f"{lang}.lang")
    if os.path.exists(src_file):
        with open(src_file, "r", encoding="utf-8") as f:
            for line in f:
                if not line.startswith("pack.name=") and not line.startswith("pack.description="):
                    lines.append(line.rstrip("\n"))

    lines.extend([
        "",
        "pack.name=Simple Technician",
        "pack.description=Simple Technician - Modular Resource Pack (1.26.71.1)",
        f"st.config.master_title={t['master_title']}",
        f"st.config.master_desc={t['master_desc']}",
        f"st.config.advanced_title={t['adv_title']}",
        f"st.opt.aesthetic={t['aesthetic']}",
        f"st.opt.bossbar={t['bossbar']}",
        f"st.opt.guides={t['guides']}",
        f"st.opt.quick_loot={t['quick_loot']}",
        f"st.opt.redstone={t['redstone']}",
        f"st.opt.be_tech={t['be_tech']}",
        f"st.opt.hitboxes={t['hitboxes']}",
        f"st.opt.lightlevel={t['lightlevel']}",
        f"st.opt.nofog={t['nofog']}",
        "hud.menu.modules_section=Módulos",
        "hud.menu.crosshair_section=Miras (36)",
        "hud.menu.hotbar_section=Hotbar"
    ])

    with open(os.path.join(OUT_TEXTS, f"{lang}.lang"), "w", encoding="utf-8") as out:
        out.write("\n".join(lines) + "\n")

print("Idiomas generados correctamente en Simple_Technician/texts/.")
