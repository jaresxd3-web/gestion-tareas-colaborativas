# Sistema de Gestión de Tareas Colaborativas

Proyecto académico para demostrar el uso de Git, GitHub, ramas, Pull Requests, resolución de conflictos y CI básico.

## Funcionalidades
- Registrar tareas.
- Listar tareas.
- Marcar tareas como completadas.
- Eliminar tareas.
- Guardar los datos localmente en `tareas.json`.

## Requisitos
- Python 3.10 o superior.
- Git.

## Ejecución
```bash
python app.py
```

## Ejecutar pruebas
```bash
python -m unittest discover -s tests -v
```

## Flujo de colaboración sugerido
1. Mantener `main` como rama estable.
2. Crear una rama por función: `feature/crear-tarea`, `feature/listar-tareas`, `feature/completar-tarea`.
3. Realizar commits pequeños y descriptivos.
4. Publicar la rama y abrir un Pull Request hacia `main`.
5. Solicitar revisión a otro integrante y esperar que las pruebas de GitHub Actions finalicen correctamente.
6. Resolver cualquier conflicto antes de integrar.

## Demostración de conflicto
En dos ramas diferentes, modificar la misma línea de este README (por ejemplo, el texto de la descripción). Integrar una rama y luego intentar integrar la otra. Git mostrará un conflicto que debe resolverse editando el archivo, quitando los marcadores `<<<<<<<`, `=======` y `>>>>>>>`, y guardando el contenido final.

## Seguridad
No subir contraseñas, tokens, claves API ni archivos `.env`. El archivo local `tareas.json` se excluye mediante `.gitignore`.

## Versión de práctica
v0.1.0

## Flujo de trabajo con Git

Este proyecto utiliza Git y GitHub para organizar
el desarrollo colaborativo.

### Ramas

- main: versión principal del proyecto.
- feature/mejora-readme: mejoras en la documentación.

### Pruebas automatizadas

Las pruebas se ejecutan mediante GitHub Actions
cuando se realizan cambios o Pull Requests.
