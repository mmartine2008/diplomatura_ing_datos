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
