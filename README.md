# Aplicación de Gestión de Tareas

Este proyecto contiene dos implementaciones de una aplicación web de gestión de tareas, una usando **Flask** y otra usando **Django**.

## 🚀 Características

- ✅ Crear, editar y eliminar tareas
- ✅ Marcar tareas como completadas/pendientes
- ✅ Interfaz moderna y responsive con Bootstrap
- ✅ API REST para integración con otros sistemas
- ✅ Base de datos SQLite para almacenamiento

## 📁 Estructura del Proyecto

```
aplicacion/
├── flask_app/              # Aplicación Flask
│   ├── app.py             # Aplicación principal
│   ├── templates/         # Plantillas HTML
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── agregar.html
│   │   ├── editar.html
│   │   └── tarea.html
│   └── tareas.db         # Base de datos (se crea automáticamente)
│
├── django_app/            # Aplicación Django
│   ├── manage.py
│   ├── gestion_tareas/    # Configuración del proyecto
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── tareas/            # Aplicación de tareas
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── templates/
│   └── db.sqlite3        # Base de datos (se crea después de migraciones)
│
├── requirements.txt       # Dependencias del proyecto
└── README.md            # Este archivo
```

## 🛠️ Instalación

### 1. Crear un entorno virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🎯 Ejecutar la Aplicación Flask

1. Navegar al directorio de Flask:
```bash
cd flask_app
```

2. Ejecutar la aplicación:
```bash
python app.py
```

3. Abrir en el navegador:
```
http://localhost:5000
```

La base de datos se creará automáticamente al ejecutar la aplicación por primera vez.

## 🎯 Ejecutar la Aplicación Django

1. Navegar al directorio de Django:
```bash
cd django_app
```

2. Crear las migraciones:
```bash
python manage.py makemigrations
```

3. Aplicar las migraciones:
```bash
python manage.py migrate
```

4. (Opcional) Crear un superusuario para acceder al panel de administración:
```bash
python manage.py createsuperuser
```

5. Ejecutar el servidor de desarrollo:
```bash
python manage.py runserver
```

6. Abrir en el navegador:
```
http://localhost:8000
```

7. (Opcional) Acceder al panel de administración:
```
http://localhost:8000/admin
```

## 📡 API REST

Ambas aplicaciones incluyen endpoints de API REST:

### Flask
- `GET /api/tareas` - Obtener todas las tareas
- `GET /api/tarea/<id>` - Obtener una tarea específica
- `POST /api/tarea` - Crear una nueva tarea (JSON)

### Django
- `GET /api/tareas/` - Obtener todas las tareas
- `GET /api/tarea/<id>/` - Obtener una tarea específica

Ejemplo de uso:
```bash
# Obtener todas las tareas (Flask)
curl http://localhost:5000/api/tareas

# Obtener todas las tareas (Django)
curl http://localhost:8000/api/tareas/
```

## 🔧 Diferencias entre Flask y Django

### Flask
- ✅ Framework minimalista y flexible
- ✅ Más control sobre la estructura del proyecto
- ✅ Ideal para proyectos pequeños/medianos
- ✅ Menos "magia" - más código explícito
- ✅ Base de datos creada automáticamente

### Django
- ✅ Framework completo con "baterías incluidas"
- ✅ Estructura de proyecto más estandarizada
- ✅ Panel de administración automático
- ✅ Sistema de formularios integrado
- ✅ ORM más robusto
- ✅ Requiere migraciones para la base de datos

## 📝 Notas

- Ambas aplicaciones usan SQLite como base de datos por defecto
- Las claves secretas en ambos proyectos son de desarrollo - **cambiarlas en producción**
- El modo debug está activado - **desactivarlo en producción**

## 🎨 Tecnologías Utilizadas

- **Backend**: Flask / Django
- **Base de Datos**: SQLite
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Python**: 3.8+

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.
