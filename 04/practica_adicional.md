# Sección 1:  Arquitectura de Pipelines y Entorno en la Nube (Bloque 1)
## Ejercicio 01: Selección en la Escala de Procesamiento [Criterio Arquitectónico]
Una empresa logística recibe cada madrugada un archivo CSV con 120.000 registros de entregas del día anterior y necesita limpiar direcciones, calcular tiempos de demora y actualizar un reporte antes de las 08:00 AM. Justifique por qué Excel (Nivel 1) y Apache Kafka (Nivel 4) son opciones inadecuadas para este escenario, y explique por qué un flujo por lotes en Python/Pandas (Nivel 2) es la alternativa óptima.

**Rta.:** Para Microsoft Excel, u otros parecidos, el volumen de registros es de menos de 50.000 registros, dado que para mas registros, colapsa la memoria.

## Ejercicio 02 Ruptura del Contrato de Calidad [Gobernanza de Datos]
Explique con sus propias palabras qué significa afirmar que la calidad de datos es un 'contrato entre el Ingeniero de Datos y los consumidores de la información'. Proporcione dos consecuencias concretas que sufriría un equipo de Inteligencia de Negocios si el pipeline entregara precios almacenados como texto y categorías fragmentadas.

**Rta.:** Refiere al acuerdo explicito, entre los procesos de extracción y trnasformación de los datos y los consumidores de la información. Esto quiere decir, el nivel de confianza de quienes hacen analisis de los datos, sobre la calidad de los mismos, suponiendo que los mismos se reciben en forma correcta. Si los datos no llegan en forma correcta, por ejemplo si son montos o valores, llegan con un simbolo $, se romperán las sumatorias y se producirán valores inexactos. Como consecuencias podemos identificar:
1. Desiciones financieras erróneas
2. perdida de confianza en el departamento de tecnología
3. Reprocesamiento y corrección de los datos, en los equipos tecnológicos

## Ejercicio 03 Mapeo de Componentes del Pipeline [Diseño End-to-End]
Una clínica médica desea automatizar el procesamiento de sus encuestas diarias de satisfacción enviadas por correo electrónico en formato CSV para visualizarlas en un tablero directivo sin gastar en licencias de software. Diseñe la arquitectura de 4 etapas (Fuente, Ingesta/Procesamiento, Almacenamiento y Consumo) especificando qué herramienta utilizaría en cada paso.

**Rta.**:

1. *Fuente*: El archivo CSV se sube con fecha y hora a una carpeta de Google Drive (DataLake).
2. *Ingesta/Procesamiento*: Una agenda de Google Notebook, lee el archivo, lo limpia, lo normaliza, completa y elimina nulos y duplicados. Genera un nuevo archivo purificado y listo para importar.
3. *Almacenamiento*: Se utiliza Google Cloud Storage para almacenar el CSV limpio
4. *Consumo*: Los datos actualizados y saneados se exploran con Google Looker Studio.

## Ejercicio 05 Configuración Inicial del Cuaderno [Código Python]
Escriba el bloque de código Python correspondiente al Paso 0 de un notebook en Google Colab que importe las librerías pandas, numpy, matplotlib.pyplot, seaborn y warnings, suprima las advertencias innecesarias en consola y confirme por pantalla que el entorno está listo.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings, os, re
```
## Ejercicio 06 Uso Estratégico de Celdas Markdown [Documentación Técnica]
Explique cuál es la diferencia estructural entre un archivo de script tradicional (**.py**) y un cuaderno interactivo (**.ipynb**), detallando por qué intercalar celdas de Markdown entre bloques de código mejora la mantenibilidad y auditoría de un pipeline de ingeniería.

**Rta.:** Un archivo .py contiene únicamente instrucciones ejecutables. Por otro lado un cuaderno interactivo .ipynb organiza el trabajo en bloques independientes denominados celdas. Estas celdas pueden ser bloques de codigo Python o celdas de texto formato MarkDown. La utilización de este tipo último de celdas permite documentar cada etapa del pipeline dentro del mismo cuaderno facilitando la auditoría y el mantenimiento futuro por parte de otros miembros del equipo.

# Sección 2 Ingesta, Diagnóstico Inicial y Estandarización Estructural (Bloque 2)
## Ejercicio 07 Inmutabilidad de la Capa Cruda (Raw Data) [Ingesta Segura]
Analice el siguiente fragmento de código escrito por un analista junior. Identifique el error metodológico respecto a la preservación de los datos originales y reescriba el código aplicando las buenas prácticas de inmutabilidad vistas en el Bloque 2.

```python
from google.colab import drive
drive.mount('/content/drive')
df = pd.read_csv('/content/drive/MyDrive/datos/ventas_2026.csv')
df = df.dropna() # Modificación directa sobre la única referencia en memoria
```
Una regla de oro en la Ingeniería de Datos es jamás sobreescribir el archivo original durante la ingesta. Al leer el CSV, lo almacenamos en una variable dedicada (por ejemplo, df_raw) para conservar una copia intacta de referencia y trabajamos las transformaciones sobre una copia activa (df). Es importante mantener intacta la capa original de datos. Si solo guardamos la capa transformada y luego descubrimos que habia algo mal en la logica de los datos, no podriamos volver a aplicar el proceso sobre los datos iniciales.

Lo correcto hubiera sido realizar una copia de los datos en otro elemento:
```python
from google.colab import drive
drive.mount('/content/drive')
df = pd.read_csv('/content/drive/MyDrive/datos/ventas_2026.csv')
df_original = df.copy() # Crea una copia sin modificaciones
df = df.dropna() 
```

## Ejercicio 08 Interpretación de Tipos Inferidos (Dtypes) [Diagnóstico Estructural]
Al ejecutar df.info() sobre una tabla de 100.000 transacciones, observa que la columna 'unit_price' figura con tipo de dato 'object' en lugar de 'float64', y que 'transaction_status' tiene 100.000 valores no nulos, pero al ejecutar value_counts(dropna=False) aparecen 'Completed', 'complete', 'completed' y 'NAN'. Diagnostique qué está ocurriendo en ambas columnas.

** Rta.: ** 
1. En la columna 'unit_price' seguramente tenga caracteres de tipo '$' que transforman el valor en un objeto o un tipo String. Aplicar técnica de *Limpieza Monetaria y Reglas de Negocio sobre Valores Negativos*.
2. En la columna 'transaction_status' aparece la misma descripcion escrita de distintas formas. Se debe aplicar una técnica de *Tratamiento de Textos y Reducción de Dispersión Categórica*.


## Ejercicio 09 Normalización de Metadatos a Snake Case [Código Python]
Un DataFrame cargado desde un sistema CRM posee los siguientes nombres de columnas: ['Transaction ID ', 'Customer Name', 'Payment Method ', 'Total Amount']. Escriba una instrucción vectorizada en Pandas que limpie los espacios en los extremos, convierta todo a minúsculas y reemplace los espacios intermedios por guiones bajos (snake_case).

```python
df.columns = (df.columns
              .str.strip()
              .str.lower()
              .str.replace(' ', '_', regex=False))
```

## Ejercicio 10 Filas Completas vs. Clave Primaria [Gestión de Duplicados]
Explique la diferencia exacta en el comportamiento y en el resultado de ejecutar df.drop_duplicates() frente a ejecutar df.drop_duplicates(subset=['transaction_id']). ¿Por qué en el dataset de la clase el primer comando eliminó solo 194 filas mientras que el segundo eliminó cerca de 6.000?

**Rta.:** En el primer caso, solo elimina una fila, si todos los valores del registro se encuentran repetidos. En el segundo caso, solo elimina si la transaction_id esta repetida. En el caso de ejemplo, quiere decir que solo 194 filas, coincide todo (clave primaria y resto de los datos), mientras que 6000 filas tenian la misma clave primaria. 

## Ejercicio 11 Depuración en Tablas de Historial de Estados [Reglas de Negocio]
Suponga que ingiere datos de una tabla de auditoría donde cada vez que un pedido cambia de estado se inserta una nueva fila con el mismo 'order_id' y una columna 'updated_at'. Se observan dos filas para el pedido ORD-500: la primera con estado 'Pending' a las 10:00 AM y la segunda con estado 'Completed' a las 10:05 AM. Escriba la secuencia de código en Pandas para conservar únicamente el estado final vigente.

* (1) primero estandariza los textos de estado y método de pago; 
* (2) establece una jerarquía de estados donde 'Completed' prevalece sobre 'Pending';
* (3) ejecuta df.drop_duplicates

```python
    prioridad = {
        'Pending': 1,
        'Completed': 2
    }
    
    df['prioridad'] = df['status'].map(prioridad)

    df = df.sort_values(
        by=['order_id', 'prioridad'],
        ascending=[True, False]
    )
    df = df.drop_duplicates(subset=['order_id'], keep='first')

    # Remove auxiliary column
    df = df.drop(columns=['prioridad'])

    # Reset index
    df = df.reset_index(drop=True)

```

## Ejercicio 12 Riesgo de Agrupar Nulos en Claves Primarias [Auditoría de Código]
Si una columna 'transaction_id' contiene 4.500 registros con valor nulo (NaN) y ejecutamos directamente df.drop_duplicates(subset=['transaction_id']), ¿qué hará Pandas con esos 4.500 registros? Explique el riesgo de pérdida de información y cómo evitarlo.

**Rta.:** 
En un proceso de ingesta de datos (ETL/ELT), esto representa un riesgo importante de pérdida de información válida. 
Que dos registros tengan transaction_id = NaN no significa que representen la misma transacción. El identificador ausente no permite determinar si son duplicados.

En este caso, Pandas, va a dejar un solo registro, el primero que tenga NaN, y borrará el resto.

# Sección 3 Limpieza Profunda, Outliers y Feature Engineering (Bloque 3)
## Ejercicio 13 Coerción de Fechas Imposibles [Saneamiento Temporal]

En una columna de fechas aparecen registros como '2026-02-30' (30 de febrero) y textos mal formateados. Escriba la línea de código con pd.to_datetime() necesaria para transformar la columna 'transaction_date' sin que el script se detenga por error, y explique en qué se convierten las fechas inválidas.

**Rta.:** 
```python
df['transaction_date'] = pd.to_datetime(df['transaction_date'], errors='coerce')
```
La función pd.to_datetime() se encarga de analizar la cadena de texto y convertirla en un objeto temporal estandarizado. Sin embargo, si encuentra una fecha imposible, el comportamiento por defecto consiste en detener la ejecución y arrojar un error crítico. Para evitar que un único registro corrupto aborte todo el pipeline, empleamos el parámetro errors='coerce'. Esta instrucción obliga a Pandas a transformar cualquier fecha irreconocible en un valor nulo temporal nativo (NaT — Not a Time), permitiéndonos aislar y cuantificar exactamente cuántos registros inválidos existen en el lote.

