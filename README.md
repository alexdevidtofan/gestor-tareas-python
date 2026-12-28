# Gestor de tareas en Python

Programa de consola para apuntar tareas, marcarlas como completadas y conservarlas al cerrar.

> Caso académico del Máster en Big Data e Inteligencia Artificial (IEP).

## Qué problema resuelve

Una lista de tareas en memoria se pierde al cerrar el programa. Este las guarda en un archivo JSON, así que la próxima vez siguen ahí.

## Cómo se ve

```text
=== Gestor de Tareas ===
1. Mostrar tareas pendientes
2. Mostrar tareas completadas
3. Agregar nueva tarea
4. Marcar tarea como completada
5. Salir
Seleccione una opción: 1
=== Tareas Pendientes ===
1. Preparar la entrevista - Repasar las consultas SQL
2. Entregar la práctica - Subir el informe
```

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
