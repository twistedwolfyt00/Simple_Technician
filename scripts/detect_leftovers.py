import os
import re

ROOT = "Simple_Technician"
OUT_REPORT = "REPORTE_RESIDUOS.txt"

RESIDUE_PATTERNS = {
    "HUD+Rework (rutas ocultas)": r"\.texture_assets|\.ui_assets|ore_viz|orviz_ic",
    "TotalUtili (rutas viejas de iconos)": r"total_utility/quick_loot_icon|textures/ui/drop_all_icon|textures/ui/drop_one_icon|brewing_guide/ii",
    "MouseWheel (ruta carpeta vieja)": r"déesse_modules|deesse_modules/",
    "Ultramarin (shaders/PBR o entorno descartado)": r"_mers|heightmap|normal_map|textures/environment/",
    "BE_Tech_RP (material custom viejo)": r"be_tech_rp\.material"
}

findings = []

if not os.path.exists(ROOT):
    print(f"Aviso: No se encontro la carpeta {ROOT}. Omitiendo analisis de residuos.")
    with open(OUT_REPORT, "w", encoding="utf-8") as out:
        out.write("Omitido: Carpeta Simple_Technician no encontrada.\n")
    raise SystemExit(0)

for root_dir, _, files in os.walk(ROOT):
    for f in sorted(files):
        if not f.endswith((".json", ".lang")):
            continue
        full_path = os.path.join(root_dir, f).replace("\\", "/")
        try:
            with open(full_path, "r", encoding="utf-8-sig", errors="ignore") as file:
                lines = file.readlines()
            for line_num, line in enumerate(lines, 1):
                for pack_label, pattern in RESIDUE_PATTERNS.items():
                    if re.search(pattern, line):
                        findings.append(f"[{pack_label}] {full_path} (Línea {line_num}): {line.strip()}")
        except Exception:
            continue

with open(OUT_REPORT, "w", encoding="utf-8") as out:
    if not findings:
        out.write("Limpieza verificada: 0 residuos detectados en Simple_Technician.\n")
        print("0 residuos detectados. Omitiendo alertas.")
    else:
        out.write(f"Se detectaron {len(findings)} posibles residuos:\n")
        out.write("=" * 60 + "\n\n")
        for item in findings:
            out.write(item + "\n")
        print(f"Reporte generado en {OUT_REPORT} con {len(findings)} coincidencias.")
