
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

## Estructura del proyecto

```text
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
```

## Requisitos

- Python 3.10 o superior.
- Git instalado.
- Una cuenta de GitHub para colaborar.

## Instalación y ejecución

1. Clonar el repositorio:

```bash
git clone https://github.com/jaresxd3-web/gestion-tareas-colaborativas.git
```

2. Entrar en la carpeta del proyecto:

```bash
cd gestion-tareas-colaborativas
```

3. Ejecutar la aplicación:

```bash
python app.py
```

## Ejecutar pruebas

Para ejecutar las pruebas automatizadas:

```bash
python -m unittest discover -s tests -v
```

## Integración continua (CI)

El proyecto utiliza GitHub Actions para ejecutar pruebas automatizadas cuando se realizan cambios mediante `push` o Pull Requests hacia la rama principal.

Esto permite detectar errores antes de integrar modificaciones al proyecto.

## Flujo de colaboración con Git

1. Mantener `main` como rama principal y estable.
2. Crear una rama independiente para cada modificación.
3. Realizar commits pequeños y descriptivos.
4. Publicar los cambios en GitHub.
5. Crear un Pull Request hacia `main`.
6. Solicitar la revisión de otro integrante.
7. Comprobar que las pruebas automatizadas finalicen correctamente.
8. Integrar los cambios después de su revisión.

### Ramas utilizadas

- `main`: versión principal del proyecto.
- `feature/mejora-readme`: mejoras en la documentación.

## Resolución de conflictos

Para demostrar la resolución de conflictos, dos integrantes pueden modificar la misma línea del README desde ramas diferentes.

Al intentar integrar ambas modificaciones, Git puede detectar un conflicto. Este debe resolverse revisando los cambios y conservando el contenido correcto.

Durante la resolución se deben eliminar los marcadores:

Después de resolver el conflicto, se guarda el archivo y se confirma la modificación mediante un nuevo commit.

## Seguridad

Para proteger el proyecto:

- No publicar contraseñas, tokens ni claves API.
- No subir archivos `.env`.
- Excluir archivos locales o información privada mediante `.gitignore`.
- Revisar los cambios antes de realizar un commit.

## Versión

**v0.1.0**

Proyecto académico de práctica de Git y GitHub.

