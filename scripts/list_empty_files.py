import os

ROOT = "Simple_Technician"
OUT_FILE = "ARCHIVOS_PENDIENTES.txt"

pending = []

for root_dir, _, files in os.walk(ROOT):
    for f in sorted(files):
        full_path = os.path.join(root_dir, f).replace("\\", "/")
        try:
            if os.path.getsize(full_path) == 0:
                pending.append(f"[VACIO] {full_path}")
                continue
            if f.endswith(".json"):
                with open(full_path, "r", encoding="utf-8-sig", errors="ignore") as jf:
                    content = jf.read().strip()
                if not content or content == "{}":
                    pending.append(f"[PENDIENTE] {full_path}")
        except Exception as e:
            pending.append(f"[ERROR LECTURA] {full_path} -> {e}")

with open(OUT_FILE, "w", encoding="utf-8") as out:
    out.write(f"Total de archivos pendientes por programar: {len(pending)}\n")
    out.write("=" * 60 + "\n\n")
    for line in pending:
        out.write(line + "\n")

print(f"Lista generada en {OUT_FILE} ({len(pending)} archivos encontrados).")
