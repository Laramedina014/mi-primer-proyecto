# Blog Django - Entrega Final

Blog web desarrollado con Django enfocado en **Health Data & Bioanalytics**.

## Descripción

Proyecto web completo con gestión de usuarios, perfiles personalizados, publicación y administración de artículos con soporte multimedia, búsqueda dinámica y paginación.

## Funcionalidades principales

- **Gestión de posts (CRUD):** creación, edición, detalle y eliminación de publicaciones con imágenes.
- **Búsqueda y paginación:** filtrado dinámico por título y contenido con `Q` (`icontains`) y navegación paginada.
- **Autenticación y perfiles (`accounts`):** registro, login, logout, cambio de contraseña y edición de perfil con avatar.
- **Seguridad y experiencia (UX):** rutas protegidas con `@login_required`, permisos de autor en publicaciones, mensajes flash y estados vacíos.

## Estructura del proyecto

- `blog_project/`: configuración principal del proyecto (`settings.py`, `urls.py`).
- `posts/`: app de publicaciones (modelos, formularios, vistas CRUD, búsqueda y templates).
- `accounts/`: app de usuarios (modelo `Perfil`, formularios de edición y autenticación).
- `media/`: almacenamiento local de imágenes y avatares (ignorado en Git).
- `requirements.txt`: dependencias del proyecto (Django, Pillow).

## Instalación y ejecución

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/Laramedina014/mi-primer-proyecto.git
   cd mi-primer-proyecto
   ```

2. **Crear y activar el entorno virtual:**

   En Windows:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   En Linux o macOS:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias y migrar:**

   ```bash
   pip install -r requirements.txt
   python manage.py migrate
   ```

4. **Ejecutar el servidor:**

   ```bash
   python manage.py runserver
   ```

5. **Ingresar desde el navegador en:** http://127.0.0.1:8000/