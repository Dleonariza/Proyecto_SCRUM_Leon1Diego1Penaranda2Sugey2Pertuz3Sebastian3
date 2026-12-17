# MotoRápido — Proyecto SCRUM

Sistema de consola en Python para gestionar las órdenes de servicio del taller de motos MotoRápido, construido con el marco de trabajo SCRUM.

## 1. Integrantes y roles

| Integrante | Rol SCRUM | Responsabilidades |
|---|---|---|
| Sugey Peñaranda | Product Owner | Representa los intereses de Don Hernán. Mantiene y prioriza el Product Backlog. Escribe las historias y sus criterios de aceptación. Acepta o rechaza cada historia en la Sprint Review. Incorpora la solicitud de cambio en el refinamiento. |
| Diego León | Scrum Master (y cliente simulado, Don Hernán) | Facilita el Sprint Planning, los Daily Standups, la Review y la Retrospectiva. Registra los impedimentos y ayuda a resolverlos. Mantiene el tablero y toma las capturas. Como cliente simulado, responde las dudas del equipo y envía la solicitud de cambio al terminar el Sprint 1. |
| Sebastián Pertuz | Equipo de Desarrollo | Estima, se compromete con el Sprint, construye el incremento en Python, mantiene el archivo JSON y hace la demostración en la Review. |

## 2. Enlaces

- **Video de sustentación (YouTube):** [YouTube](https://youtu.be/FRarBl5U-Vo)
- **Tablero Kanban (Trello):** [Trello](https://trello.com/b/pCYAy2xh/motor%C3%A1pido-sprint-1)

### Estructura del tablero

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
cd Proyecto_SCRUM_Leon1Diego1Penaranda2Sugey2Pertuz3Sebastian3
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

### Funcionalidades identificadas en la entrevista

| ID | Funcionalidad | Fuente (entrevista) |
|---|---|---|
| F1 | Registrar clientes (nombre, cédula, celular) | «Del cliente: nombre, cédula y celular» |
| F2 | Registrar motos (placa, marca, modelo, kilometraje) con placa validada y sin duplicados | «De la moto: placa, marca, modelo y el kilometraje» / «que no me dejen registrar dos veces la misma placa» |
| F3 | Abrir orden de servicio con la falla y asignarla a un mecánico | «Tengo tres mecánicos. Cada moto se le asigna a uno» |
| F4 | Controlar el estado: Recibida → Diagnóstico → Reparación → Lista → Entregada | «Necesito saber en qué estado va cada moto» |
| F5 | Consultar el estado de una moto por placa | «Laura debería poder buscar por la placa» |
| F6 | Registrar repuestos (cantidad y precio) y calcular el total con mano de obra | «El sistema debería sacar el total» |
| F7 | Ver el historial de una moto por placa | «Quiero ver todas las veces que ha venido y qué se le hizo» |
| F8 | Reporte diario: motos que entraron, entregadas y total facturado | «Cuántas motos entraron, cuántas se entregaron y cuánto se facturó» |
| F9 | Reporte de motos con más de 3 días sin estar listas | «Qué motos llevan más de tres días en el taller sin estar listas» |
| F10 | Permisos por rol: Laura registra, mecánicos cambian el estado de sus motos, Don Hernán ve plata y reportes | «Todos pueden hacer todo? No…» |
| F11 | Funcionar sin internet y guardar en archivo (JSON) | «Tiene que funcionar sin conexión, y si se cierra el programa no se puede perder la información» |
| F12 | Mensajes claros para personas poco técnicas | «Mis mecánicos no saben mucho de computadores, así que los mensajes deben ser claros» |

**Supuesto:** la entrevista no da los nombres de los mecánicos; en el sistema se registran como «Mecánico 1», «Mecánico 2» y «Mecánico 3».

## 5. Product Backlog

### Épicas

| Épica | Nombre | Objetivo |
|---|---|---|
| E1 | Recepción de motos | Registrar clientes y motos con datos válidos |
| E2 | Órdenes de servicio | Abrir órdenes, asignarlas a mecánicos y controlar su estado |
| E3 | Consulta y seguimiento | Buscar por placa el estado actual y el historial |
| E4 | Cobro | Repuestos, mano de obra y total |
| E5 | Reportes y control | Cierre del día, motos atrasadas y permisos por rol |

### Backlog priorizado

| Orden | ID | Historia | Épica | Prioridad | Puntos | Sprint |
|---|---|---|---|---|---|---|
| 1 | HU-01 | Registrar cliente | E1 | Alta | 2 | 1 |
| 2 | HU-02 | Registrar moto con placa válida | E1 | Alta | 5 | 1 |
| 3 | HU-03 | Abrir orden y asignar mecánico | E2 | Alta | 5 | 1 |
| 4 | HU-04 | Consultar estado por placa | E3 | Alta | 3 | 1 |
| 5 | HU-05 | Cambiar estado de la orden | E2 | Alta | 3 | 1 |
| 6 | HU-10 | Permisos por rol | E5 | Media | 5 | 2 |
| 7 | HU-06 | Registrar repuestos | E4 | Media | 5 | 2 |
| 8 | HU-07 | Calcular total | E4 | Media | 3 | 2 |
| 9 | HU-08 | Historial por placa | E3 | Media | 5 | 3 |
| 10 | HU-09 | Reporte del día | E5 | Media | 5 | 3 |
| 11 | HU-11 | Motos atrasadas | E5 | Media | 3 | 3 |

Estimación en puntos con escala Fibonacci (1, 2, 3, 5, 8) por planning poker entre los tres integrantes.

### Historias de usuario

#### HU-01 — Registrar cliente · E1 · Prioridad Alta · 2 pts
**Como** recepcionista (Laura) **quiero** registrar un cliente con su nombre, cédula y celular **para** dejar de anotarlo en el cuaderno.

Criterios de aceptación:
1. Dado que ingreso nombre, cédula y celular válidos, cuando confirmo, entonces el cliente queda guardado y veo «Cliente registrado correctamente».
2. Dado que dejo un campo vacío, cuando intento guardar, entonces veo un mensaje claro («El nombre no puede estar vacío») y no se guarda.
3. Dado que la cédula ya existe, entonces el sistema avisa «Ya existe un cliente con esa cédula» y no la duplica.
4. La cédula y el celular solo aceptan números; si no, mensaje claro.
5. **No se pierde información:** el cliente se guarda en `datos.json` en el momento y sigue ahí al cerrar y abrir el programa.
6. **Funciona sin internet** (no usa ninguna conexión).
7. **Mensajes claros** y en español sencillo.

#### HU-02 — Registrar moto con placa válida · E1 · Prioridad Alta · 5 pts
**Como** recepcionista **quiero** registrar una moto (placa, marca, modelo y kilometraje) asociada a un cliente **para** saber de quién es cada moto y no repetirla.

Criterios de aceptación:
1. Dado un cliente existente, cuando registro placa, marca, modelo y kilometraje válidos, entonces la moto queda asociada a ese cliente.
2. **Validar la placa:** formato de 3 letras, 2 números y 1 letra (ej. `ABC12D`). Si escribo `abc12d` la acepta y la guarda en mayúsculas.
3. Si la placa es incorrecta (ej. `AB123`, `ABCD12`), muestra «La placa debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D» y no guarda.
4. **No se permite repetir placa:** si ya existe, mensaje «Esa placa ya está registrada».
5. El kilometraje debe ser un número entero mayor o igual a 0.
6. Si el cliente no existe, el sistema lo indica y ofrece registrarlo primero.
7. **No se pierde información** (se guarda en `datos.json`) y **funciona sin internet**.
8. **Mensajes claros.**

#### HU-03 — Abrir orden de servicio y asignar mecánico · E2 · Prioridad Alta · 5 pts
**Como** recepcionista **quiero** abrir una orden de servicio para una moto, con la falla que reporta el cliente, y asignarla a uno de los 3 mecánicos **para** saber qué mecánico tiene cada moto.

Criterios de aceptación:
1. Dada una moto registrada (buscada por placa), cuando abro la orden con la descripción de la falla y elijo un mecánico de la lista, entonces la orden queda creada con estado **Recibida** y la fecha de ingreso de hoy.
2. La falla no puede quedar vacía (mensaje claro).
3. Solo puedo elegir entre los 3 mecánicos registrados (lista numerada).
4. Si la placa no existe, mensaje «No hay una moto con esa placa. Regístrela primero».
5. Si la moto ya tiene una orden abierta (no entregada), el sistema avisa antes de abrir otra.
6. **No se pierde información** (JSON) y **funciona sin internet**.
7. **Mensajes claros.**

#### HU-04 — Consultar estado por placa · E3 · Prioridad Alta · 3 pts
**Como** recepcionista **quiero** buscar una moto por su placa y ver el estado de su orden **para** contestarle al cliente «¿ya está mi moto?» sin molestar al mecánico.

Criterios de aceptación:
1. Dada una placa con orden activa, cuando la busco, entonces veo placa, cliente, estado actual, mecánico asignado y fecha de ingreso.
2. Si la placa no existe, mensaje «No se encontró ninguna moto con esa placa».
3. Si la moto existe pero no tiene orden abierta, mensaje «Esta moto no tiene una orden en el taller».
4. La búsqueda acepta minúsculas y mayúsculas, y valida el formato con mensaje claro.
5. **Funciona sin internet** y lee los datos desde `datos.json` (**no se pierde información**).
6. **Mensajes claros.**

#### HU-05 — Cambiar estado de una orden · E2 · Prioridad Alta · 3 pts
**Como** mecánico **quiero** cambiar el estado de una moto (Diagnóstico, Reparación, Lista, Entregada) **para** que el taller sepa en qué va cada moto.

Criterios de aceptación:
1. El estado solo avanza en orden: Recibida → Diagnóstico → Reparación → Lista → Entregada.
2. Si intento saltarme un estado, mensaje «No se puede pasar de X a Y. El siguiente estado es Z».
3. Se registra la fecha y hora de cada cambio.
4. El cambio queda guardado en `datos.json` (**no se pierde información**) y **funciona sin internet**.
5. **Mensajes claros** al terminar («La moto ABC12D ahora está en Reparación»).
6. La restricción de que cada mecánico solo cambie sus motos se implementa con los permisos por rol (HU-10, Sprint 2).

#### HU-06 — Registrar repuestos de una orden · E4 · Prioridad Media · 5 pts
**Como** dueño (Don Hernán) **quiero** agregar a cada orden los repuestos usados con cantidad y precio **para** cobrarle al cliente lo correcto.

Criterios de aceptación:
1. La cantidad es un entero mayor que 0 y el precio es mayor que 0.
2. Se pueden agregar varios repuestos por orden.
3. Se guarda en `datos.json` (**no se pierde información**).
4. **Mensajes claros.**
5. **Funciona sin internet.**

#### HU-07 — Calcular total de la orden · E4 · Prioridad Media · 3 pts
**Como** dueño **quiero** registrar la mano de obra y ver el total (mano de obra + repuestos) **para** saber cuánto cobrar.

Criterios de aceptación:
1. Total = mano de obra + suma de (cantidad × precio) de los repuestos.
2. El total se muestra desglosado.
3. Se guarda al cerrar la orden (**no se pierde información**).
4. **Mensajes claros.**
5. **Funciona sin internet.**

#### HU-08 — Ver historial de una moto por placa · E3 · Prioridad Media · 5 pts
**Como** dueño **quiero** ver todas las visitas de una placa y lo que se le hizo **para** saber, por ejemplo, cuándo fue el último cambio de aceite.

Criterios de aceptación:
1. Muestra la lista cronológica de órdenes (fecha, falla, estado final, repuestos).
2. Placa sin historial: mensaje claro.
3. Los datos se leen desde `datos.json` (**no se pierde información**).
4. **Funciona sin internet.**

#### HU-09 — Reporte del día · E5 · Prioridad Media · 5 pts
**Como** dueño **quiero** ver cuántas motos entraron, cuántas se entregaron y cuánto se facturó hoy **para** cerrar el día.

Criterios de aceptación:
1. Muestra las tres cifras correctas para la fecha elegida.
2. Si no hay datos, mensaje claro.
3. Solo el dueño puede verlo (HU-10).
4. **Funciona sin internet.**

#### HU-10 — Permisos por rol · E5 · Prioridad Media · 5 pts
**Como** dueño **quiero** que cada persona solo haga lo que le corresponde (Laura registra; mecánicos solo cambian el estado de sus motos; yo veo plata y reportes) **para** proteger la información.

Criterios de aceptación:
1. Al iniciar el programa se elige el rol (y el mecánico). Don Hernán no pidió contraseñas, así que no se usan.
2. Un mecánico no puede cambiar el estado de una moto que no es suya (mensaje claro).
3. Solo el dueño ve totales y reportes; Laura no ve reportes.
4. **Funciona sin internet.**

#### HU-11 — Reporte de motos atrasadas · E5 · Prioridad Media · 3 pts
**Como** dueño **quiero** ver qué motos llevan más de 3 días en el taller sin estar listas **para** actuar sobre las atrasadas.

Criterios de aceptación:
1. Lista las órdenes con más de 3 días y estado distinto a Lista o Entregada.
2. Muestra placa, mecánico y días en el taller.
3. Si no hay motos atrasadas, mensaje claro.
4. **Funciona sin internet.**

### Definición de Hecho (Definition of Done)

- El código corre con `python main.py` sin errores.
- Cumple todos los criterios de aceptación de la historia.
- Guarda en `datos.json` y la información sigue ahí al reabrir el programa.
- Mensajes claros en español.
- Probado a mano según `PLAN_DE_PRUEBAS.md`.
- Commit subido a `main` y tarjeta movida a «Hecho».

## 6. Sprint 1

### Sprint Planning
**Fecha:** 15-dic-2026, 21:12 · **Facilita:** Diego León (SM) · **Participan:** Sugey Peñaranda (PO), Diego León (SM), Sebastián Pertuz (Dev)

**Objetivo del Sprint:** Que Laura pueda dejar el cuaderno: registrar un cliente con su moto, abrir una orden asignada a un mecánico, cambiar el estado y consultar por placa en qué va la moto, guardando todo en un archivo JSON, sin internet y con mensajes claros.

**Duración:** del 15-dic-2026 al 16-dic-2026.

**Capacidad:** unas 5 horas de desarrollo de Sebastián, más unas 3,75 horas de pruebas, tablero y documentación de Sugey y Diego.

**Historias comprometidas (18 puntos):**

| ID | Historia | Épica | Prioridad | Puntos |
|---|---|---|---|---|
| HU-01 | Registrar cliente | E1 | Alta | 2 |
| HU-02 | Registrar moto con placa válida | E1 | Alta | 5 |
| HU-03 | Abrir orden de servicio y asignar mecánico | E2 | Alta | 5 |
| HU-04 | Consultar estado por placa | E3 | Alta | 3 |
| HU-05 | Cambiar estado de una orden | E2 | Alta | 3 |

**Justificación:** Don Hernán pidió primero registrar al cliente con su moto, abrir la orden y buscar por placa. Repuestos, total, historial, reportes y permisos pueden esperar, así que quedan en el backlog para los siguientes sprints.

**Acuerdos:**
- Una historia pasa a «Hecho» solo si cumple la Definición de Hecho y la PO la acepta en la Review.
- Sebastián hace un commit por historia; Sugey y Diego suben sus propios archivos.
- Los Daily Standups se hacen por Meet: qué hice, qué haré y qué me bloquea.
- Si a mitad del sprint HU-05 no alcanza, se informa en el Daily y se pasa al Sprint 2.

### Sprint Backlog

| Historia | Tarea | Responsable | Horas |
|---|---|---|---|
| Base | Estructura del proyecto y `main.py` con el menú | Sebastián | 0,5 |
| Base | `Modules/almacenamiento.py`: cargar y guardar `datos.json` | Sebastián | 0,75 |
| Base | `datos.json` inicial con los 3 mecánicos | Sugey | 0,25 |
| HU-01 | Registrar cliente y validar cédula y celular | Sebastián | 0,5 |
| HU-01 | Pruebas de cédula y celular | Sugey | 0,25 |
| HU-02 | `Modules/validaciones.py`: validar placa ABC12D | Sebastián | 0,25 |
| HU-02 | `tests/test_validaciones.py` con placas válidas e inválidas | Sugey | 0,5 |
| HU-02 | Registrar moto, evitar placas repetidas y vincularla al cliente | Sebastián | 0,75 |
| HU-03 | Abrir orden: elegir mecánico, estado Recibida y fecha | Sebastián | 0,75 |
| HU-04 | Consultar por placa y mostrar el estado | Sebastián | 0,5 |
| HU-05 | Cambiar estado en orden, con fecha y hora | Sebastián | 0,75 |
| Todas | `PLAN_DE_PRUEBAS.md` con casos de cada criterio | Diego | 0,75 |
| Todas | Probar a mano cada historia y reportar defectos | Diego | 0,5 |
| Todas | Mantener Trello y tomar las capturas | Diego | 0,5 |
| Todas | Documentar dailies, Review y retro en el README | Sugey y Diego | 1 |
| **Total** | | | **8,75** |

Las tareas están como checklist dentro de cada tarjeta del tablero.

### Daily Standups

#### Daily 1 — 15-dic-2026, 21:12 (Google Meet)
| Integrante | Hizo | Hará | Impedimentos |
|---|---|---|---|
| Sugey Peñaranda (PO) | Escribió la visión, los objetivos, el alcance y el backlog priorizado (HU-01 a HU-11). | Subir la visión al README y revisar los criterios de las historias del Sprint 1. | La prioridad de HU-11 no coincidía en el backlog; quedó en Media. |
| Diego León (SM) | Creó el repositorio, agregó al README los integrantes y los enlaces, armó el tablero de Trello con el backlog y los checklists, y facilitó el Sprint Planning. | Invitar al equipo al tablero, hacerlo público, tomar la captura 1 y preparar el plan de pruebas. | Tablero privado y equipo sin invitar. |
| Sebastián Pertuz (Dev) | Revisó las historias y las tareas del Sprint 1 que le tocan y clonó el repositorio. | Crear la estructura base con main.py, almacenamiento.py para guardar y leer datos.json, y la validación de placa. | Ninguno. |

#### Daily 2 — 16-dic-2026, 09:14 (Google Meet)
| Integrante | Hizo | Hará | Impedimentos |
|---|---|---|---|
| Sugey Peñaranda (PO) | Subió al README la visión, los objetivos y el alcance. | Ajustar los criterios de HU-01 y HU-03 y documentar el Planning y el backlog en el README. | Dos criterios no coincidían con lo que se iba a programar (rango de la cédula en HU-01 y segunda orden abierta en HU-03); se ajustan en las historias. |
| Diego León (SM) | Facilitó el Planning y el Daily 1, tomó la captura 1 y movió validaciones.py a la carpeta Modules/. | Cambiar el enlace de Trello del README, probar a mano HU-01 a HU-03 cuando estén y tomar la captura 2. | El README tenía un enlace de invitación de Trello; se cambió por el enlace del tablero y se dejó público. |
| Sebastián Pertuz (Dev) | Creó la estructura base, main.py, almacenamiento.py y las validaciones de placa, cédula y celular. | Programar registros (HU-01 y HU-02) y órdenes (HU-03, HU-04 y HU-05). | validaciones.py quedó fuera de la carpeta Modules/; Diego la movió. |

#### Daily 3 — 16-dic-2026, 16:42 (Google Meet)
| Integrante | Hizo | Hará | Impedimentos |
|---|---|---|---|
| Sugey Peñaranda (PO) | Ajustó los criterios de HU-01 y HU-03. | Documentar el Planning y el backlog en el README y aceptar o rechazar HU-01 a HU-05 en la Review. | Ninguno. |
| Diego León (SM) | Probó a mano HU-01 a HU-03 y tomó la captura 2. | Corregir los imports, facilitar la Review y la Retro, enviar la solicitud de cambio como Don Hernán y tomar la captura 3. | Ninguno. |
| Sebastián Pertuz (Dev) | Subió registros (HU-01 y HU-02) y órdenes (HU-03, HU-04 y HU-05). | Terminar el menú de main.py y hacer la demo en la Review. | main.py no arrancaba (ModuleNotFoundError: No module named 'registros') por los imports dentro de Modules/; Diego los corrigió a las 16:45. |

### Sprint Review
**Fecha:** 16-dic-2026, 17:17 · **Demo:** Sebastián Pertuz (Dev) · **Decide:** Sugey Peñaranda (PO) · **Cliente simulado:** Diego León (Don Hernán) · **Facilita:** Diego León (SM)

**Cómo fue la demo:** Sebastián ejecutó `python main.py` y mostró cada historia en orden, con casos buenos y de error: cédula repetida, placa mal escrita (`AB123`), placa en minúsculas (`abc12d`), placa duplicada, salto de estado no permitido y placa inexistente. Al final cerró y volvió a abrir el programa para mostrar que los datos seguían en `datos.json`.

| Historia | Criterios cumplidos | Decisión del PO | Observación |
|---|---|---|---|
| HU-01 Registrar cliente | 7/7 | ✅ Aceptada | Además exige cédula de 5 a 10 dígitos y celular de 10 dígitos que empiece por 3. |
| HU-02 Registrar moto | 8/8 | ✅ Aceptada | La placa en minúsculas se guarda en mayúsculas. |
| HU-03 Abrir orden | 7/7 | ✅ Aceptada | Si la moto ya tiene orden abierta, avisa y no deja abrir otra. |
| HU-04 Consultar estado | 6/6 | ✅ Aceptada | Muestra los dos mensajes de «no encontrada» y «sin orden». |
| HU-05 Cambiar estado | 5/5 | ✅ Aceptada | El criterio 6 (cada mecánico solo cambia sus motos) se pasó a HU-10, Sprint 2. |

**Resultado:** 5 de 5 historias aceptadas, 18 de 18 puntos.

**Comentario del cliente (Don Hernán):** «Esto sí me sirve. Laura ya puede registrar al cliente con su moto y decirle en qué va sin ir a preguntarle al mecánico. Con esto dejo el cuaderno.»

**Solicitud de cambio (al terminar la demo):** «Muchachos, se me olvidaba: cuando una moto quede lista, quiero ver el número de celular del cliente en pantalla para llamarlo de una vez.» La PO la anota para el refinamiento como HU-12.

### Retrospectiva
**Fecha:** 16-dic-2026, 17:24 · **Facilita:** Diego León (SM) · **Participan:** Sugey Peñaranda (PO), Diego León (SM), Sebastián Pertuz (Dev) · **Técnica:** Continuar / Comenzar / Dejar de hacer

| Continuar | Comenzar | Dejar de hacer |
|---|---|---|
| Hacer los Daily por Meet, con lo que hice, lo que haré y los impedimentos. | Probar cada historia contra sus criterios antes de moverla en el tablero. | Mover tarjetas a «Hecho» antes de que la PO las acepte en la Review. |
| Un commit por historia, cada uno desde su propia cuenta. | Acordar los nombres de archivos y carpetas antes de programar. | Dejar el README y la documentación para el final. |
| Usar el checklist de tareas de Trello con responsable y horas. | Revisar los criterios de aceptación con el Dev en el Planning. | Compartir enlaces de invitación del tablero en lugar del enlace público. |

**Lo que salió bien:** se terminaron las 5 historias comprometidas y las pruebas pasan. Los datos se guardan en `datos.json` y no se pierden al cerrar el programa.

**Lo que salió mal:** el sprint arrancó un día tarde, los imports no coincidían con la carpeta `Modules/`, dos criterios no coincidían con el código y las tarjetas se movieron a «Hecho» antes de la Review.

**Acciones de mejora concretas:**
| Acción | Responsable | Para cuándo | Cómo sabemos que se cumplió |
|---|---|---|---|
| Ninguna tarjeta pasa a «Hecho» sin la aceptación de la PO en la Review. | Diego (SM) | Sprint 2 | En la captura del tablero antes de la Review no hay historias del sprint en «Hecho». |
| Definir la estructura de carpetas y los nombres de módulos en el Planning. | Sebastián (Dev) | Planning del Sprint 2 | La estructura queda escrita en el README antes del primer commit de código. |
| Revisar los criterios de cada historia con el Dev antes de comprometerla. | Sugey (PO) | Planning del Sprint 2 | Cero diferencias entre criterios y código en la Review del Sprint 2. |

### Métricas

### Métricas del Sprint 1
| Métrica | Valor |
|---|---|
| Puntos comprometidos | 18 |
| Puntos completados (aceptados por la PO) | 18 |
| **Velocidad** | 18 puntos |
| **Tasa de terminado** | 18 ÷ 18 × 100 = 100 % |
| Historias comprometidas / aceptadas | 5 / 5 |
| Historias rechazadas | 0 |
| Horas planificadas en el Sprint Backlog | 8,75 h |
| Daily Standups realizados | 3 |
| Impedimentos registrados / resueltos | 6 / 6 |

**Cómo se calcula:**
- **Velocidad:** suma de los puntos de las historias aceptadas en la Review (2 + 5 + 5 + 3 + 3 = 18).
- **Tasa de terminado:** puntos completados ÷ puntos comprometidos × 100.

**Uso para el Sprint 2:** con una velocidad de 18 puntos, el Sprint 2 se planifica con 15 puntos, para no comprometer más de lo que el equipo ya demostró que puede terminar.

## 7. Refinamiento y Sprint 2
### Solicitud de cambio recibida
> «Muchachos, se me olvidaba: cuando una moto quede lista, quiero ver el número de celular del cliente en pantalla para llamarlo de una vez.»
> — Don Hernán (cliente simulado por Diego León)

Recibida el 16-dic-2026 por Google Meet, al terminar la demo de la Sprint Review, con el Sprint 1 ya cerrado.

### Análisis
- **Tipo:** historia nueva (HU-12). Toca el cambio de estado a «Lista» de HU-05, que ya está aceptada.
- **Esfuerzo:** 2 puntos. Solo muestra un mensaje con datos que ya existen en `datos.json`.
- **Valor:** alto. Laura deja de buscar el número del cliente cuando la moto está lista.
- **Decisión de la PO:** prioridad **Alta**. Entra de primera en el Sprint 2, porque el Sprint 1 ya estaba cerrado y no se cambia un sprint en curso.

### Historia nueva
#### HU-12 — Mostrar celular del cliente cuando la moto queda Lista · E2 · Prioridad Alta · 2 pts · Sprint 2
**Como** recepcionista (Laura) **quiero** ver en pantalla el celular del cliente cuando una moto pasa a «Lista» **para** llamarlo de una vez.

Criterios de aceptación:
1. Dado que cambio una orden a «Lista», entonces veo «Moto ABC12D lista. Llame a [nombre del cliente] al [celular]».
2. El mensaje solo aparece en el cambio a «Lista», no en los demás estados.
3. Los datos del cliente se leen de `datos.json` (**no se pierde información**) y **funciona sin internet**.
4. **Mensajes claros.**

### Backlog repriorizado
| Orden | ID | Historia | Épica | Prioridad | Puntos | Sprint |
|---|---|---|---|---|---|---|
| 1 | HU-01 | Registrar cliente | E1 | Alta | 2 | 1 ✅ |
| 2 | HU-02 | Registrar moto con placa válida | E1 | Alta | 5 | 1 ✅ |
| 3 | HU-03 | Abrir orden y asignar mecánico | E2 | Alta | 5 | 1 ✅ |
| 4 | HU-04 | Consultar estado por placa | E3 | Alta | 3 | 1 ✅ |
| 5 | HU-05 | Cambiar estado de la orden | E2 | Alta | 3 | 1 ✅ |
| 6 | HU-12 | Mostrar celular al quedar Lista *(cambio)* | E2 | Alta | 2 | 2 |
| 7 | HU-10 | Permisos por rol | E5 | Media | 5 | 2 |
| 8 | HU-06 | Registrar repuestos | E4 | Media | 5 | 2 |
| 9 | HU-07 | Calcular total de la orden | E4 | Media | 3 | 2 |
| 10 | HU-08 | Historial por placa | E3 | Media | 5 | 3 |
| 11 | HU-09 | Reporte del día | E5 | Media | 5 | 3 |
| 12 | HU-11 | Motos atrasadas | E5 | Media | 3 | 3 |

### Sprint 2 (solo planificado, no se desarrolla)
**Objetivo:** Que Laura pueda llamar al cliente en cuanto su moto quede lista, que cada persona solo haga lo que le corresponde y que Don Hernán sepa cuánto cobrar por cada orden.

| ID | Historia | Prioridad | Puntos |
|---|---|---|---|
| HU-12 | Mostrar celular al quedar Lista | Alta | 2 |
| HU-10 | Permisos por rol | Media | 5 |
| HU-06 | Registrar repuestos | Media | 5 |
| HU-07 | Calcular total de la orden | Media | 3 |
| **Total** | | | **15** |

**Por qué 15 puntos:** la velocidad del Sprint 1 fue 18 puntos. Se comprometen 15 para dejar margen, porque HU-10 cambia cómo entra cada usuario al programa.

**Por qué este orden:** HU-12 es lo que pidió Don Hernán y es pequeña. HU-10 completa el criterio de HU-05 que quedó pendiente (cada mecánico solo cambia sus motos). HU-06 va antes de HU-07, porque el total necesita los repuestos.

**Sprint 3 (futuro):** HU-08, HU-09 y HU-11.

## 8. Evidencias

### Tablero Kanban
![Tablero al inicio del Sprint 1](evidencias/Trello%20inicial.png)
![Tablero a la mitad del Sprint 1](evidencias/Tablero%20mitad%20de%20sprint%201.png)
![Tablero al final del Sprint 1](evidencias/Tablero_trello_final.png)

### Daily Standups
![Daily 1](evidencias/Definicion%20de%20roles%20y%20entrevista%20con%20el%20cliente.png)
![Daily 2](evidencias/Daily%202%20-%20validaciones%20y%20continuacion%20de%20registrar%20cliente.png)
![Daily 3](evidencias/daily3.png)

## 9. Transcripción del video

### 1. Presentación () · Todos

**[] Diego León (Scrum Master):** Hola, somos el equipo de MotoRápido y en este video les mostramos cómo usamos SCRUM para construir el primer incremento del sistema del taller de Don Hernán. Yo soy Diego León, el Scrum Master. Mi trabajo es facilitar las ceremonias, cuidar que el equipo siga SCRUM y ayudar a quitar los impedimentos. En este proyecto también hago el papel de Don Hernán, el cliente.

**[] Sugey Peñaranda (Product Owner):** Hola, soy Sugey Peñaranda, la Product Owner. La PO representa al cliente: define la visión, escribe y prioriza el Product Backlog, y en la Sprint Review acepta o rechaza cada historia según sus criterios de aceptación.

**[] Sebastián Pertuz (Desarrollador):** Hola, soy Sebastián Pertuz y soy el equipo de desarrollo. El equipo estima las historias, se compromete con el sprint y construye el incremento. Yo programé el sistema en Python, con un menú de consola y un archivo JSON donde se guarda todo.

### 2. Visión y funcionalidades () · Product Owner

**[] Sugey Peñaranda (Product Owner):** Don Hernán tiene un taller de motos que se llama MotoRápido. Hoy controla todo en un cuaderno: las hojas se pierden, los clientes llaman todo el día preguntando si su moto ya está y no se sabe qué mecánico tiene cada moto. Tiene tres mecánicos y una recepcionista, Laura.

**[] Sugey Peñaranda (Product Owner):** De la entrevista sacamos la visión. Para el taller MotoRápido, que hoy trabaja con un cuaderno, el sistema MotoRápido es un programa de consola en Python que permite registrar clientes, motos y órdenes de servicio, consultar el estado de una moto por su placa, controlar el trabajo de cada mecánico y conocer lo facturado. A diferencia del cuaderno, guarda todo en un archivo, funciona sin internet y tiene permisos según quién lo usa.

**[] Sugey Peñaranda (Product Owner):** De esa entrevista identificamos doce funcionalidades, de la F1 a la F12, que están en el README con la frase de Don Hernán de donde salió cada una. Por ejemplo: registrar clientes y motos, controlar el estado de la orden, buscar por placa, calcular el total con repuestos, ver el historial de una moto, el reporte del día, las motos atrasadas y los permisos por rol.

**[] Sugey Peñaranda (Product Owner):** Don Hernán también nos puso cuatro condiciones que se cumplen en todo el sistema: que no se pierda la información, que funcione sin internet, que los mensajes sean claros porque sus mecánicos no saben mucho de computadores, y que no se pueda registrar dos veces la misma placa.

### 3. Product Backlog () · Product Owner

**[] Sugey Peñaranda (Product Owner):** Con eso armé el Product Backlog. Está organizado en cinco épicas: Recepción de motos, Órdenes de servicio, Consulta y seguimiento, Cobro, y Reportes y control. Dentro de ellas hay once historias, de la HU-01 a la HU-11, cada una con prioridad, puntos y criterios de aceptación.

**[] Sugey Peñaranda (Product Owner):** Les leo la HU-01, registrar cliente: «Como recepcionista quiero registrar un cliente con su nombre, cédula y celular para dejar de anotarlo en el cuaderno». Tiene siete criterios. Uno: si ingreso datos válidos, el cliente se guarda y veo «Cliente registrado correctamente». Dos: si dejo un campo vacío, veo un mensaje claro y no se guarda. Tres: si la cédula ya existe, el sistema avisa y no la duplica. Cuatro: la cédula y el celular solo aceptan números. Cinco: se guarda en datos.json y sigue ahí al cerrar y abrir el programa. Seis: funciona sin internet. Siete: los mensajes son claros y en español sencillo.

**[] Sugey Peñaranda (Product Owner):** La segunda es la HU-04, consultar estado por placa: «Como recepcionista quiero buscar una moto por su placa y ver el estado de su orden para contestarle al cliente si ya está su moto sin molestar al mecánico». Tiene seis criterios. Uno: si la placa tiene una orden activa, veo placa, cliente, estado, mecánico y fecha de ingreso. Dos: si la placa no existe, dice «No se encontró ninguna moto con esa placa». Tres: si la moto no tiene orden, dice «Esta moto no tiene una orden en el taller». Cuatro: acepta mayúsculas y minúsculas y valida el formato. Cinco: funciona sin internet y lee de datos.json. Seis: mensajes claros.

**[] Sugey Peñaranda (Product Owner):** Priorizamos según lo que Don Hernán necesita primero para dejar el cuaderno: registrar, abrir la orden, cambiar el estado y buscar por placa. Por eso esas cinco historias son de prioridad Alta, y el cobro, el historial y los reportes son Media. Estimamos con planning poker en escala Fibonacci: la HU-01 vale 2 puntos porque es un solo registro, y la HU-02 vale 5 porque además valida la placa y no deja repetirla.

### 4. Sprint Planning y Dailies () · Scrum Master

**[] Diego León (Scrum Master):** Hicimos el Sprint Planning el 15 de diciembre por Google Meet. El objetivo del Sprint 1 fue que Laura pudiera dejar el cuaderno: registrar un cliente con su moto, abrir una orden asignada a un mecánico, cambiar el estado y consultar por placa en qué va la moto, guardando todo en un archivo JSON y sin internet.

**[] Diego León (Scrum Master):** Comprometimos cinco historias, de la HU-01 a la HU-05, que suman dieciocho puntos. Cada historia la dividimos en tareas con responsable y horas, en el checklist de su tarjeta: Sebastián el código, Sugey las pruebas automáticas, yo el plan de pruebas, el tablero y las capturas, y la documentación entre Sugey y yo. En total son ocho horas y tres cuartos.

**[] Diego León (Scrum Master):** Este es el tablero de Trello, con las listas Product Backlog, Sprint 2 planificado, Por hacer, En progreso y Hecho. Aquí está la captura del inicio, con las cinco historias en Por hacer; la de la mitad, con las historias avanzando en En progreso; y la del final, con todo en Hecho después de que la Product Owner las aceptó.

**[] Diego León (Scrum Master):** Hicimos tres Daily Standups por Google Meet, cada uno con lo que hice, lo que voy a hacer y los impedimentos. Tuvimos seis impedimentos y los resolvimos todos. El tablero estaba privado y sin el equipo, así que lo invité y lo hice público. La prioridad de la HU-11 no coincidía en el backlog y quedó en Media. El README tenía un enlace de invitación de Trello y lo cambiamos por el público. Dos criterios no coincidían con el código y Sugey los ajustó. Los imports no coincidían con la carpeta Modules y Sebastián los corrigió. Y las tarjetas se movieron a Hecho antes de la Review, así que las devolvimos a En progreso.

**[] Diego León (Scrum Master):** Ahora Sebastián nos muestra el incremento.

### 5. Sprint Review () · Desarrollo + Product Owner

**[] Sebastián Pertuz (Desarrollador):** Ejecuto el programa con python main.py. Este es el menú principal, con las opciones para registrar cliente, registrar moto, abrir orden, consultar estado y cambiar estado. Todo es de consola y solo usa la biblioteca estándar de Python.

**[] Sebastián Pertuz (Desarrollador):** HU-01, registrar cliente. Escribo el nombre Carlos Ruiz, la cédula y el celular, y sale «Cliente registrado correctamente». Si dejo el nombre vacío, me dice que no puede estar vacío. Y si repito la misma cédula, me dice «Ya existe un cliente con esa cédula» y no lo duplica.

**[] Sugey Peñaranda (Product Owner):** La HU-01 cumple sus siete criterios. La acepto.

**[] Sebastián Pertuz (Desarrollador):** HU-02, registrar moto. Escribo la placa en minúsculas, abc12d, la marca, el modelo y el kilometraje, y la guarda en mayúsculas asociada a Carlos. Ahora el caso de error: escribo la placa mal, AB123, y el sistema dice «La placa debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D». Y si repito ABC12D, dice «Esa placa ya está registrada».

**[] Sugey Peñaranda (Product Owner):** La HU-02 cumple sus ocho criterios, incluida la validación de placa. Aceptada.

**[] Sebastián Pertuz (Desarrollador):** HU-03, abrir orden. Busco la placa ABC12D, escribo la falla, «la moto no prende», y elijo el mecánico de la lista numerada. La orden queda en estado Recibida con la fecha de hoy. Si intento abrir otra orden para la misma moto, me avisa que ya tiene una orden abierta y no deja abrir otra.

**[] Sugey Peñaranda (Product Owner):** La HU-03 cumple sus siete criterios. Aceptada.

**[] Sebastián Pertuz (Desarrollador):** HU-04, consultar estado por placa. Busco abc12d en minúsculas y veo la placa, el cliente, el estado, el mecánico y la fecha de ingreso. Si busco una placa que no existe, dice «No se encontró ninguna moto con esa placa».

**[] Sugey Peñaranda (Product Owner):** La HU-04 cumple sus seis criterios. Aceptada.

**[] Sebastián Pertuz (Desarrollador):** HU-05, cambiar estado. Paso la orden de Recibida a Diagnóstico y me confirma el cambio con fecha y hora. Si intento saltar directo a Lista, dice que no se puede pasar de Diagnóstico a Lista y que el siguiente estado es Reparación.

**[] Sebastián Pertuz (Desarrollador):** Ahora cierro el programa y lo vuelvo a abrir. Consulto otra vez ABC12D y la información sigue ahí. Este es el archivo datos.json, con el cliente, la moto y la orden con su historial de estados. Así se cumple que no se pierda la información.

**[] Sugey Peñaranda (Product Owner):** La HU-05 cumple sus cinco criterios. El sexto, que cada mecánico solo cambie sus motos, lo pasamos a la HU-10 del Sprint 2, como dice la historia. Aceptada. En total acepto cinco de cinco historias, los dieciocho puntos del sprint.

### 6. Retrospectiva () · Todos

**[] Diego León (Scrum Master):** Hicimos la Retrospectiva con Continuar, Comenzar y Dejar de hacer. Yo quiero continuar con los Daily por Google Meet, porque nos mostraron los impedimentos a tiempo. Quiero comenzar a probar cada historia contra sus criterios antes de moverla en el tablero. Y debemos dejar de mover tarjetas a Hecho antes de que la Product Owner las acepte.

**[] Sugey Peñaranda (Product Owner):** Yo quiero continuar usando el checklist de tareas de Trello con responsable y horas. Quiero comenzar a revisar los criterios de aceptación con Sebastián en el Planning, porque dos no coincidían con el código. Y debemos dejar de dejar el README y la documentación para el final.

**[] Sebastián Pertuz (Desarrollador):** Yo quiero continuar haciendo un commit por historia, cada uno desde su cuenta, porque así se ve el avance en GitHub. Quiero comenzar a acordar los nombres de archivos y carpetas antes de programar, para no repetir el problema de los imports. Y debemos dejar de compartir enlaces de invitación del tablero en lugar del enlace público.

**[] Diego León (Scrum Master):** De ahí salieron tres acciones de mejora. Yo me encargo de que ninguna tarjeta pase a Hecho sin la aceptación de la PO. Sebastián define la estructura de carpetas en el Planning del Sprint 2. Y Sugey revisa los criterios con el desarrollador antes de comprometer cada historia.

**[] Diego León (Scrum Master):** En métricas: comprometimos dieciocho puntos y la PO aceptó dieciocho. La velocidad del Sprint 1 es de dieciocho puntos y la tasa de terminado es dieciocho entre dieciocho por cien, o sea el cien por ciento, con cinco de cinco historias aceptadas.

### 7. Refinamiento y Sprint 2 (13:00 – 15:00) · Product Owner

**[] Sugey Peñaranda (Product Owner):** Al terminar la Review, Don Hernán nos hizo una solicitud de cambio por Google Meet: cuando una moto quede lista, quiere ver el celular del cliente en pantalla para llamarlo de una vez. El Sprint 1 ya estaba cerrado, así que no la metimos en ese sprint: la llevamos al refinamiento. Ahí vimos que es una historia nueva, pequeña, de dos puntos, que toca el cambio a Lista de la HU-05 y que tiene mucho valor, porque Laura deja de buscar el número del cliente.

**[] Sugey Peñaranda (Product Owner):** Así nació la HU-12: «Como recepcionista quiero ver en pantalla el celular del cliente cuando una moto pasa a Lista para llamarlo de una vez». Sus criterios: al cambiar a Lista aparece «Moto ABC12D lista. Llame a» el nombre del cliente «al» su celular; el mensaje solo sale en el cambio a Lista; los datos se leen de datos.json y funciona sin internet; y los mensajes son claros. Le di prioridad Alta y la puse sexta en el backlog, justo después de las historias del Sprint 1.

**[] Sugey Peñaranda (Product Owner):** El Sprint 2 queda solo planificado, no lo desarrollamos. Tiene la HU-12, la HU-10 de permisos por rol, la HU-06 de repuestos y la HU-07 del total de la orden: quince puntos. Comprometimos menos que nuestra velocidad de dieciocho para dejar margen, porque la HU-10 cambia cómo entra cada usuario al programa. La HU-12 va primero porque la pidió Don Hernán y es pequeña, la HU-10 completa el criterio que quedó pendiente de la HU-05, y la HU-06 va antes que la HU-07 porque el total necesita los repuestos. El historial, el reporte del día y las motos atrasadas quedan para el Sprint 3.

**[] Sugey Peñaranda (Product Owner):** Con esto cerramos el Sprint 1 de MotoRápido. Gracias por vernos.