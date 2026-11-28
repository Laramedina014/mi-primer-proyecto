# Blog Django - Preentrega 11: Autenticación, Usuarios y Perfiles

Blog web desarrollado con Django enfocado en **Health Data & Bioanalytics**.

## 📄 Descripción
Este repositorio contiene la integración de un sistema completo de gestión de usuarios, perfiles personalizados con soporte de avatares y control de acceso mediante rutas protegidas, complementando el flujo CRUD y soporte multimedia de entregas anteriores.

---

## ✨ Nuevas funcionalidades incorporadas

### 1. Sistema de Autenticación
* **Registro de usuarios:** Formulario personalizado con validación de correo electrónico.
* **Inicio y cierre de sesión:** Integración de vistas de Login y Logout personalizadas.
* **Cambio de contraseña:** Flujo seguro para la actualización de claves.

### 2. Perfiles de Usuario (`accounts`)
* **Modelo `Perfil`:** Extensión del modelo `User` estándar de Django mediante relación `OneToOneField`.
* **Campos del perfil:** Avatar (`ImageField`), biografía (`TextField`) y enlace web (`URLField`).
* **Creación automática:** Generación del perfil al completar el registro.
* **Vista y edición:** Visualización del perfil con avatar y formulario combinado (`UserEditForm` + `PerfilForm`) con soporte `enctype="multipart/form-data"`.

### 3. Seguridad y Control de Acceso
* **Protección de rutas:** Decorador `@login_required` para restringir la creación, edición y eliminación de posts, así como la gestión del perfil, solo a usuarios autenticados.

---

## 📁 Estructura del proyecto

* `blog_project/`: Configuración general del proyecto (`settings.py`, `urls.py` con inclusión de rutas y soporte de media).
* `posts/`: App de publicaciones con modelos, formularios, vistas CRUD y templates.
* `accounts/`: App de autenticación y gestión de usuarios (modelo `Perfil`, formularios `UserEditForm`/`PerfilForm`, vistas de registro, perfil y logout).
* `media/`: Directorio local para almacenamiento de imágenes de posts y avatares de perfil (ignorado en Git).
* `manage.py`: Script de administración de Django.
* `.gitignore`: Exclusión de entornos virtuales (`venv/`), base de datos (`db.sqlite3`), archivos `media/` y temporales `__pycache__`.
* `requirements.txt`: Listado de dependencias (`Django` y `Pillow`).

---

## ⚙️ Instalación y puesta en marcha

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Laramedina014/mi-primer-proyecto.git
   cd mi-primer-proyecto
   ```

2. **Crear y activar el entorno virtual:**
   - En Windows (PowerShell):
     ```bash
     python -m venv venv
     venv\Scripts\Activate.ps1
     ```
   - En Linux/macOS:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar migraciones:**
   ```bash
   python manage.py migrate
   ```

5. **(Opcional) Crear un superusuario:**
   ```bash
   python manage.py createsuperuser
   ```

6. **Iniciar el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

7. **Abrir en el navegador:**
   Ingresar a [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📌 Rutas principales
* `/` : Página principal con listado de posts.
* `/accounts/registro/` : Alta de nuevos usuarios.
* `/accounts/login/` : Inicio de sesión.
* `/accounts/logout/` : Cierre de sesión y redirección al inicio.
* `/accounts/perfil/` : Visualización de datos y avatar del usuario logueado.
* `/accounts/perfil/editar/` : Formulario de edición de datos personales y avatar.
* `/accounts/password/cambiar/` : Cambio de contraseña.
