import csv
import django
import os

# Configurar Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "coaniquem.settings")
django.setup()

from administracion.models import Centro, UsuarioCentro
from solicitudes.models import Solicitud

# --- Exportar Centros ---
with open("centros.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "nombre", "codigo", "activa", "creado"])
    for c in Centro.objects.all():
        writer.writerow([c.id, c.nombre, c.codigo, c.activa, c.creado])

# --- Exportar UsuarioCentro ---
with open("usuario_centro.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "usuario", "centro"])
    for uc in UsuarioCentro.objects.select_related("user", "centro"):
        writer.writerow([uc.id, uc.user.username, uc.centro.nombre])

# --- Exportar Solicitudes ---
with open("solicitudes.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "centro", "fecha_ingreso", "fecha_salida", "estado"])
    for s in Solicitud.objects.select_related("centro", "estado"):
        writer.writerow([
            s.id,
            s.centro.nombre if s.centro else "",
            s.fecha_ingreso,
            s.fecha_salida,
            getattr(s.estado, "estado", "")
        ])

print("✅ Archivos CSV exportados correctamente: centros.csv, usuario_centro.csv, solicitudes.csv")