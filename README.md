# Sistema de Alojamiento CANIQUEN

Sistema de gestión de solicitudes de alojamiento desarrollado en Django.

## Características

- Formulario de solicitud con 6 secciones organizadas:
  - **Pasajero**: Información personal del solicitante
  - **Estadía**: Detalles del tipo de solicitud y motivo del viaje
  - **Movilidad**: Información sobre necesidades especiales de movilidad
  - **Acompañante**: Datos del acompañante (si aplica)
  - **Fechas**: Fechas de llegada y salida
  - **Transporte**: Información sobre medio de transporte y necesidades

- Interfaz moderna con navegación por pestañas
- Validación de formularios en frontend y backend
- Campos condicionales que se muestran/ocultan según las selecciones
- Diseño responsive compatible con dispositivos móviles
- Panel de administración Django integrado

## Instalación

1. **Crear entorno virtual:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar base de datos:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Crear superusuario (opcional):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Ejecutar servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

6. **Acceder a la aplicación:**
   - Formulario: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Estructura del Proyecto

```
caniquen_project/
├── caniquen_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── alojamiento/
│   ├── models.py          # Modelo de datos
│   ├── forms.py           # Formularios Django
│   ├── views.py           # Vistas
│   ├── urls.py            # URLs de la app
│   └── admin.py           # Configuración del admin
├── templates/
│   ├── base.html          # Template base
│   └── alojamiento/
│       ├── solicitud_form.html
│       └── solicitud_exitosa.html
├── manage.py
└── requirements.txt
```

## Uso

1. **Llenar el formulario:** Complete las 6 secciones del formulario navegando por las pestañas
2. **Validación:** El sistema valida automáticamente los campos obligatorios y formatos
3. **Envío:** Al enviar, se guarda la solicitud en la base de datos
4. **Confirmación:** Se muestra una página de confirmación exitosa

## Campos Condicionales

- **Movilidad reducida:** Si se marca, aparecen campos adicionales para tipo y asistencia
- **Acompañante:** Si no viaja solo, aparecen campos para datos del acompañante
- **Transporte aéreo:** Si selecciona avión, aparecen campos para vuelo y aerolínea
- **Transporte requerido:** Si se marca, aparece campo para punto de recogida

## Administración

El panel de administración permite:
- Ver todas las solicitudes
- Filtrar por tipo, fecha, etc.
- Buscar por nombre, RUT o email
- Editar solicitudes existentes
- Exportar datos

## Personalización

Para personalizar el sistema:
1. Modifique los colores en `templates/base.html` (variables CSS)
2. Agregue campos en `models.py` y ejecute migraciones
3. Actualice formularios en `forms.py`
4. Modifique templates según necesidades

## Producción

Para desplegar en producción:
1. Configure `DEBUG = False` en settings.py
2. Configure base de datos de producción
3. Configure archivos estáticos
4. Use un servidor web como Nginx + Gunicorn# Casabierta IACC – Proyecto Django

Este proyecto es una aplicación Django para gestionar solicitudes (Casabierta – Coaniquem). A continuación encontrarás cómo levantar el entorno, correr la app y ejecutar los tests (tanto con `manage.py` como con `pytest`).

## Requisitos
- Python 3.11+ (probado con 3.13)
- Virtualenv (recomendado)

Dependencias principales:
- Django 5.x
- Pytest + Pytest‑Django (para la suite QA)

## Configuración rápida
1) Crear y activar entorno virtual
- macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`
- Windows (PowerShell): `py -m venv .venv; .venv\\Scripts\\Activate.ps1`

2) Instalar dependencias mínimas
- `pip install "Django>=5.1,<6" pytest pytest-django`

3) Migraciones de base de datos (SQLite por defecto)
- `python manage.py migrate`

4) Ejecutar servidor de desarrollo
- `python manage.py runserver`

Rutas útiles (entorno normal):
- `/` → acceso/login
- `/admin/` → Django admin
- `/administracion/home/` → Home
- `/administracion/solicitudes/` → Listado de solicitudes (alias de la vista real, ver sección de URLs)

## Tests
Este repo soporta dos formas de ejecución de tests.

### 1) Tests con Django (`manage.py test`)
- Ejecuta con la configuración estándar del proyecto (`coaniquem/settings.py`).
- Comando: `python manage.py test -v 2`

### 2) Tests con Pytest (suite QA)
- Utiliza `pytest` con `pytest-django` y una configuración de tests aislada.
- Configuración:
  - `pytest.ini` → `DJANGO_SETTINGS_MODULE = coaniquem.settings_test`
  - `coaniquem/settings_test.py` → usa BD en memoria y `ROOT_URLCONF = "coaniquem.urls_test"`
  - `coaniquem/urls_test.py` → sólo enruta `solicitudes/` para aislar las pruebas
  - Plantillas minimalistas de QA para evitar dependencias de navegación global:
    - `solicitudes/templates/solicitudes/qa_list.html`
    - `solicitudes/templates/solicitudes/qa_detail.html`
- Comando: `pytest -q`

Ambas suites deberían pasar en verde. Si ejecutas `pytest` y ves errores de `NoReverseMatch: 'home'`, asegúrate que se esté usando `settings_test` (lo hace automáticamente `pytest.ini`).

## URLs y vistas de Solicitudes
- Archivo: `solicitudes/urls.py`
  - Namespace: `app_name = "solicitudes"`
  - Rutas:
    - `""` → `solicitudes_list`, name `list`
    - `"<int:pk>/"` → `solicitud_detail`, name `detail`
- Alias en entorno normal para compatibilidad de navegación (usado por `templates/base.html`):
  - Archivo: `administracion/urls.py`
  - Ruta: `"administracion/solicitudes/"` con name `solicitudes` → apunta a `solicitudes_list`

## Segmentación (scope) y permisos
- Listado (`solicitudes_list`):
  - Superusuario: ve todas las solicitudes.
  - Usuario normal: si existe `user.fundacion_id`, filtra por fundación; si no, intenta filtrar por centro (`user.ucentro.centro`); si no hay asignación, no ve elementos.
- Detalle (`solicitud_detail`):
  - Superusuario: acceso permitido a cualquier solicitud.
  - Usuario normal: 404 si la solicitud no pertenece a su fundación o centro (según corresponda).

## Migraciones relevantes
- `solicitudes/migrations/0010_alter_datospersonales_fecha_nacimiento.py`: permite `null=True, blank=True` en `DatosPersonales.fecha_nacimiento` (necesario para la suite QA).

## Problemas comunes
- `NoReverseMatch: 'home'` en pytest: indica que se intentó renderizar la plantilla base con URLs no definidas en el URLConf de test. La suite QA usa `urls_test` y plantillas QA minimalistas para evitarlo; corre `pytest` con el `pytest.ini` del repo.
- Filtro por centro vs. fundación: en QA se usa `Fundacion` como segmentación; en el entorno real también se soporta centro mediante `UsuarioCentro`.

## Notas
- Si añades modelos/campos, recuerda crear migraciones: `python manage.py makemigrations` y aplicar con `python manage.py migrate`.
- Si quieres restablecer la BD rápido, puedes borrar `db.sqlite3` (entorno local) y correr migraciones de nuevo.

---
Cualquier duda o mejora que quieras incorporar, avísame y lo ajustamos.
