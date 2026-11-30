# Blog Django - Health Data & Bioanalytics (Entrega Final)

## Descripción

Blog web completo desarrollado con Django enfocado en la divulgación de artículos sobre Health Data y Bioanalítica. La plataforma permite gestionar publicaciones con imágenes, cuenta con autenticación de usuarios, perfiles personalizados con avatar, buscador con filtros y paginación.

## Tecnologías utilizadas

- Python 3
- Django
- Pillow (manejo de imágenes)
- Bootstrap 5 (estilos y diseño responsivo)
- SQLite (base de datos por defecto)

## Funcionalidades principales

- **Publicaciones (CRUD):** creación, lectura detallada, edición y eliminación de artículos con imágenes.
- **Búsqueda y filtros:** búsqueda dinámica por título y contenido usando consultas `Q` (`icontains`).
- **Paginación:** navegación por páginas manteniendo activos los términos de búsqueda.
- **Autenticación y perfiles:** registro, login, logout, cambio de contraseña y edición de perfil con avatar.
- **Seguridad:** rutas protegidas (`@login_required`), control de autoría sobre las publicaciones y mensajes flash de estado.

## Instalación y puesta en marcha

Seguí estos pasos para clonar y ejecutar el proyecto desde cero:

### 1. Clonar el repositorio

```bash
git clone https://github.com/Laramedina014/mi-primer-proyecto.git
cd mi-primer-proyecto
```

### 2. Crear y activar el entorno virtual

En Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

En macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar migraciones

```bash
python manage.py migrate
```

### 5. Crear un superusuario (opcional para acceder a `/admin/`)

```bash
python manage.py createsuperuser
```

Seguí las instrucciones en consola para definir usuario, email y contraseña.

### 6. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

Ingresá en tu navegador a: http://127.0.0.1:8000/

## Autor

- Lara Medina