"""Publica la web compilada de la app en app/ para que los móviles se actualicen solos.

Uso (con la carpeta dist del artefacto "CestaMixta-web" ya descargada):
    python herramientas/publicar_app.py <carpeta_dist> <numero_de_compilacion> <nativo>

<nativo> es el valor de NATIVO en src/actualizar.js. Después hay que hacer commit y push de app/.
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

dist, numero, nativo = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
if not (dist / "index.html").is_file():
    sys.exit("No hay index.html en la carpeta indicada")

destino = Path(__file__).resolve().parent.parent / "app"
destino.mkdir(exist_ok=True)
for viejo in destino.glob("bundle-*.zip"):
    viejo.unlink()

version = f"1.{numero}"
archivo = destino / f"bundle-{version}.zip"
with zipfile.ZipFile(archivo, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(dist.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(dist).as_posix())

datos = {
    "version": version,
    "archivo": archivo.name,
    "checksum": hashlib.sha256(archivo.read_bytes()).hexdigest(),
    "nativo": nativo,
}
(destino / "version.json").write_text(json.dumps(datos, indent=2) + "\n", encoding="utf-8")
print(datos)
