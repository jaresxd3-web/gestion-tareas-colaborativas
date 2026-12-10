# Sistema de Gestión de Tareas Colaborativas

Proyecto académico desarrollado en Python para practicar el control de versiones y el trabajo colaborativo mediante Git y GitHub.

El proyecto permite administrar tareas desde una aplicación sencilla y demuestra el uso de ramas, commits, Pull Requests, resolución de conflictos y automatización de pruebas.

## Funcionalidades

- Registrar nuevas tareas.
- Visualizar las tareas registradas.
- Marcar tareas como completadas.
- Eliminar tareas.
- Guardar información localmente en `tareas.json`.

## Tecnologías utilizadas

- Python 3.10 o superior.
- Git.
- GitHub.
- GitHub Actions.
- SQLite no es necesario para este proyecto.

## Estructura del proyecto

text
gestion-tareas-colaborativas/
│
├── .github/
│   └── workflows/
│       └── pruebas.yml
│
├── tests/
│   └── test_app.py
│
├── app.py
├── requirements.txt
├── tareas.json.example
├── .gitignore
└── README.md
