# Preguntas de repaso

## Clase 04 . Bloque 01
1. ¿Por qué una hoja de cálculo tradicional como Excel resulta inadecuada para automatizar la limpieza de un archivo de 100.000 transacciones financieras diarias? Mencione al menos dos razones técnicas.

Rta.: Cuando el dataset supera los 100.000 registros con multiples columnas, las hojas de calculo evidencian severas dificultades como ser:
* Consumo excesivo de recursos: Las funciones de busqueda por ejemplo consumen la RAM del analista y producen bloqueos.
* Ausencia de trazabilidad antes las modificaciones
* Cambios automaticos de valores: Las hojas de calculo suelen eliminar ceros a la izquierda o reformartear fechas sin advertir al usuario.

2. En la arquitectura simulada durante la clase, ¿qué rol cumple Google Drive y qué precaución debe tenerse respecto al almacenamiento local temporal de la máquina virtual de Google Colab?

Rta.: Google Drive cumple el rol de DataLike. Respecto del almacenamiento temporal, el mismo es de hasta 100 Gb, pero se pierde toda información al salir o reiniciar la sesion.


3. ¿Cuál es la función de la librería Pandas dentro del pipeline y qué ventaja ofrece trabajar con celdas de Markdown intercaladas entre celdas de código?

## Clase 04 . Bloque 02
1. ¿Cuál es la ventaja operativa y de seguridad de montar Google Drive en Colab frente a utilizar enlaces compartidos públicos para ingerir un dataset?

**Rta.**: 
* Ventaja operativa: Pueden compartirse enlases si hay multiples usuarios
* Ventaja de seguridad: Los archivos no necesitan hacerse publicos en internet. Estan protegidos por la autenticacion de Google.

2. Si una columna de precios contiene un único registro con el símbolo '$' (por ejemplo, '$150.00'), ¿qué tipo de dato asignará Pandas a toda la columna y qué consecuencia tendrá al intentar calcular el promedio de ventas?

**Rta.**: Si algun dato contiene $ Panda lo transformara en Object o String a toda la columna. Como consecuencia el sistema fallara con un error al intentar sumarizar, o contatenara todos los strings.

3. Explique la diferencia técnica entre ejecutar df.drop_duplicates() y ejecutar df.drop_duplicates(subset=['transaction_id']). ¿En qué situación comercial el primer comando podría dejar pasar registros duplicados?

**Rta.**: La misma transaccion puede tener distintos estados, por ejemplo la transaccion T-1 , por $1500, tiene estado Pendiente, el dia 1-1-2026. Luego la misma transaccion tiene la transaccion T-1, por $1500, tiene estado Cancelada, el dia 1-10-2026. Si solo se eliminan las duplicadas, ambas transacciones sobreviven. Pero si se evalua por transaccion con "last", se va a quedar solo con la última.

## Clase 04 . Bloque 03
1. ¿Por qué es preferible imputar los valores numéricos faltantes de una columna de precios utilizando la mediana en lugar de la media aritmética?

**Rta.**: A diferencia del promedio (media), la mediana no se ve distorsionada por valores extremos muy altos o muy bajos, representando con mayor fidelidad el centro real de la distribución.

2. Explique por qué en una base de datos transaccional no se deben almacenar precios con signo negativo para representar devoluciones, y cómo debe modelarse correctamente dicha operación.

**Rta.**: Todas las magnitudes deben ir en su valor absoluto. En su lugar se debe acompañar con una columna de describa si debe sumarse o restarse.

3. ¿Qué problema técnico ocurriría si aplicáramos One-Hot Encoding (pd.get_dummies) sobre una columna que contiene 15.000 códigos postales distintos?

**Rta.**: Tendríamos 15000 columnas distintas, solo para almacenar un 1 ó 0.

## Clase 04 . Bloque 04

1. ¿Cuál es la principal diferencia arquitectónica entre un flujo ETL tradicional y un flujo ELT moderno, y qué ventaja ofrece ELT cuando cambia una regla de negocio meses después de haber ingerido los datos?

**Rta.**: 

El Paradigma ELT moderno carga los datos crudos en un Data Lake antes de transformarlos y permite auditar errores y reprocesar historiales ante cambios de negocio. Se conserva siempre una copia exacta de los datos crudos (capa Staging/Raw), permitiendo reprocesar ante nuevas reglas. En un ETL tradicional es mas dificil, porque los datos se transformaron antes de ser cargados.

2. Compare el rol operativo de Airbyte frente al de una herramienta de automatización de flujos como n8n. ¿Por qué no es recomendable utilizar n8n para ingerir tablas de millones de registros?

**Rta.**:

Si bien n8n puede utilizarse para movimientos ligeros de datos, no está diseñado para procesar millones de registros pesados en memoria, tarea donde Airbyte resulta superior.

3. ¿Qué ventajas estratégicas en materia de costos y privacidad ofrece desplegar herramientas Open Source (como Airbyte o n8n) en modalidad autohosteada (Self-Hosted) frente a contratar sus planes en la nube pública?

**Rta.**:

Herramientas de código abierto como Airbyte, dbt y n8n ofrecen una ventaja estratégica decisiva frente a soluciones cerradas: pueden desplegarse en modalidad autohosteada (Self-Hosted) dentro de los propios servidores o contenedores Docker de la organización. Al autohospedar estas plataformas, no solo se eliminan costos variables por volumen de filas procesadas, sino que se garantiza que los datos sensibles y los registros de ejecución nunca abandonen la infraestructura privada de la empresa.