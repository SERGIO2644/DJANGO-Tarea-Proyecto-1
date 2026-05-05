# DJANGO Tarea Proyecto 1 - Gestor de Tareas Avanzado

Proyecto desarrollado en Django basado en la propuesta 1: **Gestor de Tareas Avanzado**.

## Funcionalidades incluidas

- Registro de usuarios.
- Login y logout.
- CRUD de tableros.
- CRUD de columnas/listas de tareas.
- CRUD de tareas.
- Asignación de tareas a usuarios.
- Prioridad de tareas.
- Etiquetas.
- Fechas límite.
- Cambio/movimiento de tareas entre columnas.
- Panel privado: cada usuario ve sus tableros y los tableros donde tiene tareas asignadas.
- Diseño responsive.
- Admin de Django configurado para gestionar modelos.

## Modelos

- User: modelo propio de Django.
- Board.
- TaskList.
- Task.

## Instalación local

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

Después:

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abre:

```text
http://127.0.0.1:8000/
```

## Publicación

Para entregar la tarea hay que subir el proyecto a un repositorio público y publicarlo en un sistema compatible con Django, por ejemplo PythonAnywhere, Render, Railway, Fly.io o un droplet.

GitHub Pages no ejecuta Django porque solo sirve páginas estáticas.
