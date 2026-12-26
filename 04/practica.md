# Ejercicio

Selecciona un escenario. Para cada etapa del ciclo de vida:

- **a)** Cómo se gestiona el dato.
- **b)** Qué riesgo existe si no se gestiona.
- **c)** Qué herramienta o práctica recomendaría.

## Escenario elegido

### Sistema de evaluación de riesgo crediticio

Una entidad implementa scoring automatizado con datos de múltiples fuentes (bureau, transaccional y comportamental). Los modelos se actualizan mensualmente.

- **Variable clave:** perfil crediticio de un solicitante.

## Etapas del ciclo de vida

### 1. Generación y 2. Recolección

**a) Cómo se gestiona el dato**

Los datos llegan de la fuente sin procesar (RAW o crudos), por una API. Se verifica el origen y la autorización para utilizarlos.

**b) Riesgo si no se gestiona**

- Apercibimiento.
- Suspensión de la base de datos.
- Multas económicas.
- Clausura o cancelación del archivo, registro o banco de datos.

**c) Herramienta o práctica recomendada**

Implementar un formulario de consentimiento para la utilización de los datos.

### 3. Procesamiento

**a) Cómo se gestiona el dato**

El dato se almacena transformado, con registro de modificaciones (antes y después).

**b) Riesgo si no se gestiona**

Existe el riesgo de perder el valor original y no saber quién realizó la modificación ni por qué.

**c) Herramienta o práctica recomendada**

Utilizar alguna herramienta de ETL o Python.

### 4. Almacenamiento

**a) Cómo se gestiona el dato**

Se calcula el score crediticio de forma trazable y explicable.

**b) Riesgo si no se gestiona**

Existe el riesgo de no disponer de esta información.

**c) Herramienta o práctica recomendada**

Utilizar una base de datos.

### 5. Mantenimiento

**a) Cómo se gestiona el dato**

- Control de roles de acceso.
- Inventario de datos.
- Auditoría de accesos.
- Políticas de backups y restauraciones probadas.
- Plan de continuidad para sistemas críticos.
- Sistemas de alerta proactivos para detectar deterioro de los datos.
- Gestión de deuda técnica y transformaciones no documentadas.

**b) Riesgo si no se gestiona**

- Deterioro de la calidad de la información.
- Falta de disponibilidad.
- Suspensión de procesos.

**c) Herramienta o práctica recomendada**

Herramientas de auditoría, como registros en logs de actividad, y documentación mediante una wiki.

### 6. Uso

**a) Cómo se gestiona el dato**

Implementación de un data warehouse.

**b) Riesgo si no se gestiona**

Los datos pueden resultar inconsistentes.

**c) Herramienta o práctica recomendada**

Herramientas de data warehouse, OLAP y tableros de control.

### 7. Archivo y eliminación

**a) Cómo se gestiona el dato**

Se implementaría un flujo de autorización y un backup o almacenamiento diferenciado.

**b) Riesgo si no se gestiona**

Violación de la Ley 25.326 y otros riesgos para la organización.

**c) Herramienta o práctica recomendada**

DBAN o servicios cloud de purging.
