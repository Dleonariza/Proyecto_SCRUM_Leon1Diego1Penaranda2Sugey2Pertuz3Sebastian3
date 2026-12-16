# MotoRápido — Proyecto SCRUM

Sistema de consola en Python para gestionar las órdenes de servicio del taller de motos MotoRápido, construido con el marco de trabajo SCRUM.

## 1. Integrantes y roles

| Integrante | Rol SCRUM | Responsabilidades |
|---|---|---|
| Sugey Peñaranda | Product Owner | Representa los intereses de Don Hernán. Mantiene y prioriza el Product Backlog. Escribe las historias y sus criterios de aceptación. Acepta o rechaza cada historia en la Sprint Review. Incorpora la solicitud de cambio en el refinamiento. |
| Diego León | Scrum Master (y cliente simulado, Don Hernán) | Facilita el Sprint Planning, los Daily Standups, la Review y la Retrospectiva. Registra los impedimentos y ayuda a resolverlos. Mantiene el tablero y toma las capturas. Como cliente simulado, responde las dudas del equipo y envía la solicitud de cambio al terminar el Sprint 1. |
| Sebastián Pertuz | Equipo de Desarrollo | Estima, se compromete con el Sprint, construye el incremento en Python, mantiene el archivo JSON y hace la demostración en la Review. |

## 2. Enlaces

- **Video de sustentación (YouTube):** [YouTube]()
- **Tablero Kanban (Trello):** [Trello](https://trello.com/invite/b/6b21ca3698229e6c72870028/ATTI50340eb577e87c3490e764caba2d208863E4BB2F/motorapido-sprint-1)

- ### Estructura del tablero

| Lista | Uso |
|---|---|
| Product Backlog | Épicas e historias aún no comprometidas |
| Sprint 2 (planificado) | Historias que quedan para el Sprint 2 |
| Por hacer | Historias y tareas del Sprint 1 sin empezar |
| En progreso | Lo que se está haciendo |
| Hecho | Lo terminado y aceptado por el PO |

**Etiquetas:** una por épica (E1 a E5), prioridad (Alta, Media, Baja) y sprint (Sprint 1, Sprint 2, Sprint 3 futuro).

**Tarjetas:**

| Tarjeta | Etiquetas | Checklist de tareas |
|---|---|---|
| ÉPICA E1 · Recepción de motos | Épica, E1 | — |
| ÉPICA E2 · Órdenes de servicio | Épica, E2 | — |
| ÉPICA E3 · Consulta y seguimiento | Épica, E3 | — |
| ÉPICA E4 · Cobro | Épica, E4 | — |
| ÉPICA E5 · Reportes y control | Épica, E5 | — |
| HU-01 · Registrar cliente (2 pts) | E1, Alta, Sprint 1 | Tareas HU-01 + Base del proyecto |
| HU-02 · Registrar moto con placa válida (5 pts) | E1, Alta, Sprint 1 | Tareas HU-02 |
| HU-03 · Abrir orden de servicio y asignar mecánico (5 pts) | E2, Alta, Sprint 1 | Tareas HU-03 |
| HU-04 · Consultar estado por placa (3 pts) | E3, Alta, Sprint 1 | Tareas HU-04 |
| HU-05 · Cambiar estado de una orden (3 pts) | E2, Alta, Sprint 1 | Tareas HU-05 |
| Tareas transversales del Sprint 1 | Sprint 1 | Pruebas, tablero y documentación |
| HU-10 · Permisos por rol (5 pts) | E5, Media, Sprint 2 | — |
| HU-06 · Registrar repuestos de una orden (5 pts) | E4, Media, Sprint 2 | — |
| HU-07 · Calcular total de la orden (3 pts) | E4, Media, Sprint 2 | — |
| HU-08 · Ver historial de una moto por placa (5 pts) | E3, Media, Sprint 3 | — |
| HU-09 · Reporte del día (5 pts) | E5, Media, Sprint 3 | — |
| HU-11 · Reporte de motos atrasadas (3 pts) | E5, Media, Sprint 3 | — |

## 3. Cómo ejecutar el programa

Requisitos: Python 3.10 o superior. No necesita internet ni librerías externas.

```
git clone https://github.com/Dleonariza/Proyecto_SCRUM_Leon1Diego1Penaranda2Sugey2Pertuz3Sebastian3.git
cd Leon1Diego1Penaranda2Sugey2Pertuz3Sebastian3
python main.py
```

Los datos se guardan automáticamente en `datos.json` (se crea al primer uso).

## 4. Visión y funcionalidades

### Visión del proyecto

**Para** el taller MotoRápido de Don Hernán, **que** hoy controla las motos en un cuaderno donde las hojas se pierden, los clientes llaman todo el día y no se sabe quién tiene cada moto, **el sistema MotoRápido** es un programa de consola en Python **que** permite registrar clientes, motos y órdenes de servicio, consultar el estado de una moto por su placa, controlar el trabajo de cada mecánico y conocer lo facturado. **A diferencia del cuaderno**, guarda toda la información en un archivo, funciona sin internet y tiene permisos según quién lo usa.

### Objetivos

1. Reemplazar el cuaderno por un registro digital que no se pierda al cerrar el programa.
2. Saber en todo momento en qué estado está cada moto y qué mecánico la tiene.
3. Responder rápido «¿ya está mi moto?» buscando por placa.
4. Calcular el total a cobrar de cada orden (mano de obra + repuestos).
5. Conocer el cierre del día y las motos atrasadas.
6. Proteger la información según el rol (recepción, mecánico, dueño).

### Alcance

No incluye interfaz gráfica, bases de datos, frameworks, lenguajes distintos a Python ni escalamiento de SCRUM. Solo se construye el Sprint 1; el Sprint 2 queda planificado.