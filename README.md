# Gestor de tareas en Python

Programa de consola para apuntar tareas, marcarlas como completadas y conservarlas al cerrar.

> Caso académico del Máster en Big Data e Inteligencia Artificial (IEP).

![Sesión en la consola: se añade una tarea y se muestran las pendientes](docs/sesion.svg)

## Qué problema resuelve

Una lista de tareas en memoria se pierde al cerrar el programa. Este las guarda en un archivo JSON, así que la próxima vez siguen ahí.

## Tecnologías

Python, sin librerías externas.

## Cómo ejecutarlo

Probado con Python 3.15.

```bash
git clone https://github.com/alexdevidtofan/gestor-tareas-python.git
cd gestor-tareas-python
python gestor_tareas.py
```

Las tareas se guardan en `tareas.json`, en la carpeta desde la que se ejecuta.

## Estructura

```text
gestor-tareas-python/
├── docs/
│   └── sesion.svg
├── .gitignore
├── LICENSE
├── README.md
└── gestor_tareas.py
```

## Qué se practica

- Leer y escribir archivos JSON.
- Dividir un programa en funciones, cada una con una tarea.
- Comprobar lo que escribe el usuario antes de usarlo.

## Próximos pasos

- Editar y borrar tareas.
- Añadir fecha límite y ordenar por ella.
