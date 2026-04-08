# Dashboard de Legislación Mexicana

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![DRF](https://img.shields.io/badge/DRF-3.17-A30000?style=for-the-badge&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)](https://www.chartjs.org/)

Aplicación web construida con Django para la consulta, análisis y administración de +27,000 documentos legislativos de los 32 estados de México. El sistema expone una interfaz con búsqueda avanzada, filtros dinámicos y visualización analítica, además de una API REST documentada con Swagger y autenticación por tokens para consumo programático.

---

![Dashboard Principal](screenshots/home.png)

---

## Contexto

Los documentos legislativos generados por el proyecto de scraping subyacente (~27,000 archivos JSON estructurados) necesitaban una capa de acceso, consulta y análisis para ser realmente útiles. Este dashboard resuelve ese problema: transforma un corpus estático de archivos JSON en una plataforma interactiva consultable por humanos (vía UI) y por sistemas (vía API REST).

El repositorio incluye un **dataset de demostración con 41 documentos de 3 estados** (Ciudad de México, Baja California y Estado de México) para facilitar la evaluación del proyecto sin necesidad de cargar el corpus completo.

---

## Métricas del Sistema

| Métrica | Valor |
|---|---|
| Capacidad de documentos gestionables | +27,000 |
| Estados cubiertos (arquitectura) | 32 |
| Endpoints REST expuestos | 7 |
| Apps Django | 2 (`legislacion`, `accounts`) |
| Vistas web | 6 (home, lista, detalle, estadísticas, login, registro) |
| Gráficas interactivas | 3 (pie, doughnut, barras horizontales) |
| Autenticación | Sesión web + Token API |

---

## Características

| Funcionalidad | Descripción |
|---|---|
| **Dashboard principal** | Estadísticas generales con métricas por jurisdicción y status |
| **Buscador avanzado** | Búsqueda por texto con filtros combinables por jurisdicción, status y materia |
| **Vista detallada** | Metadatos completos, materias clasificadas y contenido íntegro del documento |
| **Gráficas interactivas** | Visualización con Chart.js (pie, doughnut, barras horizontales) |
| **Autenticación dual** | Login/registro por sesión para UI + tokens para API |
| **Panel de administración** | Gestión completa vía Django Admin con filtros, búsqueda y acciones en lote |
| **Importación automatizada** | Management command personalizado para cargar JSONs de forma recursiva |
| **Paginación con estado** | Navegación eficiente conservando filtros aplicados |
| **API REST documentada** | Endpoints JSON con documentación Swagger vía `drf-spectacular` |

---

## Technical Highlights

**API REST con autenticación por tokens y documentación Swagger**
La API está construida con Django REST Framework y documentada automáticamente con `drf-spectacular`, generando un Swagger UI navegable. Los endpoints públicos permiten consulta libre, mientras que el contenido íntegro de los documentos está protegido por autenticación por token, siguiendo un patrón de acceso por capas (metadata abierta, contenido restringido).

**Management command personalizado para ingesta masiva**
Se implementó un comando `importar_json` que recorre recursivamente un directorio, detecta duplicados por título, crea las materias automáticamente y normaliza los datos antes de insertarlos. Esto permite cargar el corpus completo con un solo comando sin intervención manual.

**Modelo relacional con clasificación temática M2M**
Los documentos se relacionan con las materias mediante una relación ManyToMany, permitiendo que un mismo documento pertenezca a múltiples categorías (ej: un código puede ser simultáneamente "penal", "procesal" y "seguridad"). La búsqueda por materia aprovecha esta relación para filtros compuestos.

**Filtros combinables conservando estado de paginación**
La lista de documentos implementa filtros encadenables (`?busqueda=civil&jurisdiccion=federal&status=vigente`) que se preservan al navegar entre páginas, evitando el problema típico de perder filtros al paginar.

**Separación de concerns: vistas web y API**
El proyecto separa explícitamente las vistas web (`views.py`) de las vistas API (`api_views.py`), con sus respectivos URL routers y serializers. Esto permite evolucionar ambas capas de forma independiente sin acoplamiento.

---

## Capturas

### Documentos Legislativos
Listado con barra de búsqueda, filtros dinámicos por jurisdicción, status y materia.

![Documentos](screenshots/documents.png)

### Detalle de Documento
Vista completa con metadatos organizados en dos columnas, materias como badges, enlace al documento original y contenido íntegro.

![Detalle](screenshots/detalles.png)

### Estadísticas
Gráficas interactivas: distribución por jurisdicción (pie), por status (doughnut) y top 10 materias (barras horizontales).

![Estadísticas](screenshots/statistics.png)

### Panel de Administración
Gestión de documentos y materias con filtros laterales, búsqueda, jerarquía por fecha y acciones en lote.

![Admin](screenshots/admin.png)

---

## Stack

| Capa | Tecnologías |
|---|---|
| **Backend** | Python 3.13, Django 6.0, Django REST Framework, drf-spectacular |
| **Frontend** | HTML5, CSS3, Bootstrap 5.3 (CDN), Chart.js (CDN) |
| **Base de datos** | PostgreSQL 16 |
| **Autenticación** | Django auth (sesión) + DRF TokenAuthentication |
| **Documentación API** | Swagger UI vía drf-spectacular |

---

## API REST

### Endpoints disponibles

| Método | Endpoint | Descripción | Auth |
|---|---|---|---|
| GET | `/api/documentos/` | Lista paginada de documentos | No |
| GET | `/api/documentos/{id}/` | Detalle de un documento | No |
| GET | `/api/documentos/{id}/contenido/` | Contenido completo | Token |
| GET | `/api/materias/` | Lista de materias | No |
| GET | `/api/estadisticas/` | Estadísticas agrupadas | No |
| POST | `/api/token/` | Obtener token de autenticación | No |
| GET | `/api/docs/` | Documentación Swagger | No |

### Filtros de búsqueda

```
/api/documentos/?busqueda=civil
/api/documentos/?jurisdiccion=federal
/api/documentos/?status=vigente
/api/documentos/?materia=penal
```

Los filtros son combinables: `/api/documentos/?busqueda=civil&jurisdiccion=federal`

### Autenticación por token

```bash
# 1. Obtener token
curl -X POST http://127.0.0.1:8000/api/token/ \
  -d "username=tu_usuario&password=tu_contraseña"

# 2. Usar token en endpoints protegidos
curl -H "Authorization: Token tu_token_aqui" \
  http://127.0.0.1:8000/api/documentos/1/contenido/
```

---

## Modelo de Datos

### Documento

| Campo | Tipo | Descripción |
|---|---|---|
| titulo | CharField | Nombre del documento legislativo |
| contenido | TextField | Texto completo extraído del PDF |
| ordenamiento | CharField | Tipo de ordenamiento jurídico |
| jurisdiccion | CharField | Estado de origen (CDMX, BC, EDOMEX) |
| fuente_oficial | CharField | Institución que publica el documento |
| status | CharField | Estado del documento (ej: Vigente) |
| fecha_publicacion | DateField | Fecha de publicación oficial |
| fecha_ultima_reforma | DateField | Fecha de la última reforma |
| numero_paginas | Integer | Total de páginas del documento |
| es_escaneado | Boolean | Si el PDF es escaneado |
| tiene_tablas | Boolean | Si el documento contiene tablas |
| url | URLField | Enlace al documento original |
| materias | ManyToMany | Clasificación temática (civil, penal, etc.) |

### Materia

| Campo | Tipo | Descripción |
|---|---|---|
| nombre | CharField | Nombre de la materia (unique) |

---

## Estructura del Proyecto

```
dashboard-legislacion/
├── accounts/                       # App de autenticación
│   └── views.py                    # Vista de registro de usuarios
├── dashboard_legislacion/          # Configuración principal de Django
│   ├── settings.py                 # Configuración (BD, apps, DRF)
│   ├── urls.py                     # URLs principales + auth + API
│   └── wsgi.py
├── legislacion/                    # App principal
│   ├── management/commands/
│   │   └── importar_json.py        # Command de ingesta masiva
│   ├── templates/
│   │   ├── legislacion/            # Templates del dashboard
│   │   └── registration/           # Templates de auth
│   ├── admin.py                    # Configuración Django Admin
│   ├── api_urls.py                 # URLs de la API REST
│   ├── api_views.py                # ViewSets de la API
│   ├── models.py                   # Modelos Documento y Materia
│   ├── serializers.py              # Serializers DRF
│   ├── urls.py                     # URLs web
│   └── views.py                    # Vistas web
├── screenshots/
└── manage.py
```

---

## Instalación

### Requisitos previos
- Python 3.10+
- PostgreSQL 14+ instalado y corriendo

### Pasos

**1. Clonar el repositorio**
```bash
git clone <url-del-repo>
cd dashboard-legislacion
```

**2. Entorno virtual**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
```

**3. Instalar dependencias**
```bash
pip install django psycopg2-binary django-bootstrap5 djangorestframework drf-spectacular
```

**4. Crear la base de datos**
```sql
CREATE DATABASE legislacion_mx;
```

**5. Configurar credenciales en `dashboard_legislacion/settings.py`**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'legislacion_mx',
        'USER': 'tu_usuario',
        'PASSWORD': 'tu_contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

**6. Migraciones y superusuario**
```bash
python manage.py migrate
python manage.py createsuperuser
```

**7. Importar datos (opcional)**
```bash
python manage.py importar_json "ruta/a/carpeta/datos"
```

**8. Iniciar el servidor**
```bash
python manage.py runserver
```

### Endpoints disponibles

```
http://127.0.0.1:8000/          → Dashboard
http://127.0.0.1:8000/admin/    → Panel de administración
http://127.0.0.1:8000/api/docs/ → Swagger UI
```

---

## Datos Incluidos (dataset de demo)

| Jurisdicción | Documentos | Ejemplos |
|---|---|---|
| Estado de México | 19 | Reglamentos, leyes estatales |
| Baja California | 14 | Códigos, reglamentos |
| Ciudad de México | 8 | Constitución, códigos, leyes orgánicas |

---
## Licencia

MIT — ver [LICENSE](LICENSE).

---

## Contacto

**Julian Flores Salgado**
Ingeniero en Sistemas Computacionales — Tecnológico Nacional de México
Data Engineer · Python Developer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/julian-salgado-05760834a)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:juliianfs10@gmail.com)
