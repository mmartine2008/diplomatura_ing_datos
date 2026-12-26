import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings, os, re
from scipy import stats
from datetime import datetime
from IPython.display import display

warnings.filterwarnings('ignore')
pd.set_option('display.max_columns', 20)
pd.set_option('display.float_format', '{:.2f}'.format)

plt.rcParams.update({'figure.dpi': 110, 'axes.spines.top': False,
                     'axes.spines.right': False, 'font.size': 11})
sns.set_theme(style='whitegrid', palette='muted')

print('Librerias cargadas correctamente.')

RUTA_ARCHIVO = '04_financial_transactions.csv'

if not os.path.exists(RUTA_ARCHIVO):
    print('ERROR: No se encontro el archivo en la ruta:')
    print(f'  {RUTA_ARCHIVO}')
    print()
    print('Revisa que:')
    print('  1. Hayas subido el CSV a tu Google Drive')
    print('  2. La carpeta se llame exactamente "DID_2026"')
    print('  3. El archivo se llame "04_financial_transactions.csv"')
    raise FileNotFoundError('Archivo no encontrado. Revisa la ruta de arriba.')

df_raw = pd.read_csv(RUTA_ARCHIVO)
df_original = df_raw.copy()

print(f'Dataset cargado: {df_raw.shape[0]:,} filas x {df_raw.shape[1]} columnas')
print(f'Memoria usada: {df_raw.memory_usage(deep=True).sum() / 1024**2:.1f} MB')

############## PASO 2 ############################################

n_nulos = df_raw.isnull().sum().sum()
pct_nul = n_nulos / df_raw.size * 100

print(f'Filas:       {df_raw.shape[0]:,}')
print(f'Columnas:    {df_raw.shape[1]}')
print(f'Nulos:       {n_nulos:,} ({pct_nul:.1f}% de las celdas)')
print(f'Duplicados:  {df_raw.duplicated().sum():,}')

nulos = df_raw.isnull().sum()
nulos_pct = (nulos / len(df_raw) * 100).round(1)
resumen_nulos = pd.DataFrame({'Nulos': nulos, 'Porcentaje': nulos_pct})
resumen_nulos[resumen_nulos['Nulos'] > 0].sort_values('Nulos', ascending=False)

for col in ['Payment_Method', 'Transaction_Status', 'Product_Name']:
    print(f'--- {col} ({df_raw[col].nunique()} valores distintos) ---')
    print(df_raw[col].value_counts(dropna=False).to_string())
    print()
    
# Copia independiente para no tocar df_raw
df = df_raw.copy()

# Transformamos los nombres a snake_case:
# 1. strip()   -> quita espacios ("  Nombre " -> "Nombre")
# 2. lower()   -> minusculas ("Nombre" -> "nombre")
# 3. replace() -> espacios por guion bajo ("nombre columna" -> "nombre_columna")
df.columns = (df.columns
              .str.strip()
              .str.lower()
              .str.replace(' ', '_', regex=False))

# Antes y despues
for antes, despues in zip(df_raw.columns, df.columns):
    cambio = '  <-- cambio' if antes != despues else ''
    print(f'  {antes:25s} -->  {despues}{cambio}')

############## PASO 3 ############################################

n_dup = df.duplicated().sum()
n_antes = len(df)
print(f'Filas totales: {n_antes:,}')
print(f'Duplicados encontrados: {n_dup:,}')

if n_dup > 0:
    # Miramos algunos para entender que son
    mask_dup = df.duplicated(keep=False)
    display(df[mask_dup].head(6))

    df = df.drop_duplicates(keep='first').reset_index(drop=True)
    print(f'\nEliminados. Quedaron {len(df):,} filas (se borraron {n_antes - len(df):,})')
else:
    print('No hay duplicados.')

############## PASO 4 ############################################
fechas_texto = df['transaction_date'].copy()

# errors='coerce': fecha imposible -> NaT (en vez de error)
df['transaction_date'] = pd.to_datetime(df['transaction_date'], errors='coerce')

n_invalidas = fechas_texto.notna().sum() - df['transaction_date'].notna().sum()
print(f'Fechas invalidas convertidas a NaT: {n_invalidas:,}')

if n_invalidas > 0:
    mascara_rotas = fechas_texto.notna() & df['transaction_date'].isna()
    print('\nLas mas comunes:')
    print(fechas_texto[mascara_rotas].value_counts().head(10).to_string())

print(f'\nRango de fechas validas: {df["transaction_date"].min()} a {df["transaction_date"].max()}')

# Quitamos el "$" y convertimos a numerico
df['price'] = df['price'].astype(str).str.replace('$', '', regex=False)
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Corregimos negativos con valor absoluto
n_neg_p = (df['price'] < 0).sum()
print(f'Precios negativos encontrados: {n_neg_p:,} (se corrigen con valor absoluto)')
df['price'] = df['price'].abs()
print(f'Rango final: ${df["price"].min():.2f} a ${df["price"].max():.2f}')

n_neg_q = (df['quantity'] < 0).sum()
print(f'Cantidades negativas: {n_neg_q:,}')
df['quantity'] = df['quantity'].abs()
print(f'Rango final: {df["quantity"].min():.0f} a {df["quantity"].max():.0f}')

df[['transaction_date', 'price', 'quantity']].head(8)

######## Paso 5 -- Texto categorico inconsistente ########
print('Valores originales:')
print(df['payment_method'].value_counts(dropna=False).to_string())

# strip + lower + quitar espacios internos
# "PayPal " -> "PayPal" -> "paypal" -> "paypal"
# "pay pal" -> "pay pal" -> "pay pal" -> "paypal"
# "credit card" -> "credit card" -> "credit card" -> "creditcard"
df['payment_method'] = (df['payment_method']
                        .str.strip()
                        .str.lower()
                        .str.replace(' ', '', regex=False))

# Mapeo a nombres finales legibles
metodo_map = {
    'paypal':     'PayPal',
    'creditcard': 'Credit Card',
    'cash':       'Cash'
}
df['payment_method'] = df['payment_method'].map(metodo_map).fillna(df['payment_method'])

print('Resultado:')
print(df['payment_method'].value_counts(dropna=False).to_string())

print('Valores originales:')
print(df['transaction_status'].value_counts(dropna=False).to_string())

df['transaction_status'] = df['transaction_status'].str.strip().str.lower()

status_map = {
    'completed': 'Completed',
    'complete':  'Completed',   # <-- variante a atrapar
    'pending':   'Pending',
    'failed':    'Failed'
}
df['transaction_status'] = df['transaction_status'].map(status_map)

print('Resultado:')
print(df['transaction_status'].value_counts(dropna=False).to_string())

print('Valores originales:')
print(df['product_name'].value_counts().to_string())

df['product_name'] = df['product_name'].str.strip()

productos_ok = ['Coffee Machine', 'Headphones', 'Laptop', 'Smartphone', 'Tablet']

def corregir_producto(nombre):
    if pd.isna(nombre):
        return nombre
    for prod in productos_ok:
        if prod.lower().startswith(nombre.lower()) or nombre.lower().startswith(prod.lower()):
            return prod
    return nombre

df['product_name'] = df['product_name'].apply(corregir_producto)

print('Resultado:')
print(df['product_name'].value_counts().to_string())

print(f'payment_method:     {df["payment_method"].nunique(dropna=False)} categorias')
print(f'transaction_status: {df["transaction_status"].nunique(dropna=False)} categorias')
print(f'product_name:       {df["product_name"].nunique()} categorias')

######## Paso 6 -- Nulos y outliers ########

nulos_col = df.isnull().sum()
nulos_pct_col = (nulos_col / len(df) * 100).round(1)
resumen = pd.DataFrame({'Nulos': nulos_col, 'Porcentaje': nulos_pct_col})
resumen[resumen['Nulos'] > 0].sort_values('Nulos', ascending=False)

# IDs de transaccion: generamos secuenciales
mask_id = df['transaction_id'].isna()
if mask_id.any():
    max_num = df['transaction_id'].dropna().str.extract(r'(\d+)')[0].astype(float).max()
    nuevos = [f'T{int(max_num + i + 1)}' for i in range(mask_id.sum())]
    df.loc[mask_id, 'transaction_id'] = nuevos
    print(f'transaction_id: {mask_id.sum()} generados (T{int(max_num+1)} a T{int(max_num+mask_id.sum())})')

# IDs de cliente: generamos secuenciales
mask_cid = df['customer_id'].isna()
if mask_cid.any():
    max_cnum = df['customer_id'].dropna().str.extract(r'(\d+)')[0].astype(float).max()
    nuevos_c = [f'C{int(max_cnum + i + 1)}' for i in range(mask_cid.sum())]
    df.loc[mask_cid, 'customer_id'] = nuevos_c
    print(f'customer_id:    {mask_cid.sum()} generados')

# Fechas: forward fill + backward fill
n_nat = df['transaction_date'].isna().sum()
df['transaction_date'] = df['transaction_date'].ffill().bfill()
print(f'transaction_date: {n_nat} nulos rellenados con ffill + bfill')

# Numericas: mediana
for col in ['price', 'quantity']:
    med = df[col].median()
    n = df[col].isna().sum()
    if n > 0:
        df[col] = df[col].fillna(med)
        print(f'{col}: {n} nulos rellenados con mediana ({med:.2f})')

# Status: literal "Desconocido"
n_status = df['transaction_status'].isna().sum()
df['transaction_status'] = df['transaction_status'].fillna('Desconocido')
print(f'transaction_status: {n_status} nulos -> "Desconocido"')

# Metodo de pago: moda
n_pago = df['payment_method'].isna().sum()
if n_pago > 0:
    moda = df['payment_method'].mode()[0]
    df['payment_method'] = df['payment_method'].fillna(moda)
    print(f'payment_method: {n_pago} nulos -> moda ("{moda}")')

df.isnull().sum()

for col in ['quantity', 'price']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    limite_inf = Q1 - 1.5 * IQR
    limite_sup = Q3 + 1.5 * IQR
    n_out = ((df[col] < limite_inf) | (df[col] > limite_sup)).sum()

    p01 = df[col].quantile(0.01)
    p99 = df[col].quantile(0.99)
    df[col] = df[col].clip(lower=p01, upper=p99)

    print(f'{col}: {n_out:,} outliers detectados -> winsorizados a [{p01:.2f}, {p99:.2f}]')

####### Paso 7 -- Checkpoint: crudo vs. limpio ######
comparacion = pd.DataFrame({
    'Crudo': {
        'Filas':      len(df_original),
        'Columnas':   df_original.shape[1],
        'Nulos':      int(df_original.isnull().sum().sum()),
        'Duplicados': int(df_original.duplicated().sum()),
    },
    'Limpio': {
        'Filas':      len(df),
        'Columnas':   df.shape[1],
        'Nulos':      int(df.isnull().sum().sum()),
        'Duplicados': int(df.duplicated().sum()),
    }
})
comparacion['Cambio'] = comparacion['Limpio'] - comparacion['Crudo']
display(comparacion)

df.head(10)

###### Paso 8 -- Transformacion y encoding ######

df_t = df.copy()

df_t['anio'] = df_t['transaction_date'].dt.year
df_t['mes'] = df_t['transaction_date'].dt.month
df_t['trimestre'] = df_t['transaction_date'].dt.quarter

DIAS = {0:'Lunes', 1:'Martes', 2:'Miercoles', 3:'Jueves',
        4:'Viernes', 5:'Sabado', 6:'Domingo'}
df_t['dia_semana'] = df_t['transaction_date'].dt.dayofweek.map(DIAS)

df_t[['transaction_date', 'anio', 'mes', 'trimestre', 'dia_semana']].head(8)

print('Por dia de la semana:')
print(df_t['dia_semana'].value_counts().to_string())
print()
print('Por anio:')
print(df_t['anio'].value_counts().sort_index().to_string())

######### Parte B: Normalizacion Min-Max #########
for col in ['quantity', 'price']:
    mn = df_t[col].min()
    mx = df_t[col].max()
    df_t[col + '_norm'] = (df_t[col] - mn) / (mx - mn) if mx > mn else 0.0
    print(f'{col}: [{mn:.2f}, {mx:.2f}] -> [{df_t[col + "_norm"].min():.2f}, {df_t[col + "_norm"].max():.2f}]')

df_t[['quantity', 'quantity_norm', 'price', 'price_norm']].head(6)

######### Parte C: One-Hot Encoding ############
for col in ['payment_method', 'transaction_status', 'product_name']:
    dummies = pd.get_dummies(df_t[col], prefix=col, dtype=int)
    df_t = pd.concat([df_t, dummies], axis=1)
    print(f'{col} ({df_t[col].nunique()} categorias) -> {list(dummies.columns)}')

print(f'\nDataset transformado: {df_t.shape[0]:,} filas x {df_t.shape[1]} columnas (antes eran {df.shape[1]})')

######### Paso 9 -- Validacion de calidad ######### 
completitud = (1 - df.isnull().sum().sum() / df.size) * 100

print(f'Completitud general: {completitud:.1f}%')
print(f'Nulos restantes:     {df.isnull().sum().sum()}')
print(f'Duplicados:          {df.duplicated().sum()}')

if completitud >= 95:
    print('\nCalidad: ALTA -- el dataset esta listo para analizar')
elif completitud >= 80:
    print('\nCalidad: MEDIA -- hay columnas que necesitan atencion')
else:
    print('\nCalidad: BAJA -- hay que revisar la limpieza')

comp_col = (1 - df.isnull().mean()) * 100
comp = comp_col.sort_values()
colores = ['#2e7d32' if v >= 95 else '#f57f17' if v >= 80 else '#c62828' for v in comp]

fig, ax = plt.subplots(figsize=(8, max(3, len(comp) * 0.4)))
ax.barh(comp.index, comp.values, color=colores, edgecolor='white')
ax.axvline(95, color='#2e7d32', ls='--', alpha=0.6, label='95% (alta)')
ax.set_xlim(0, 105)
ax.set_xlabel('Completitud (%)')
ax.set_title('Completitud por columna', fontweight='bold')
ax.legend(fontsize=9)
for i, v in enumerate(comp.values):
    ax.text(v + 0.3, i, f'{v:.0f}%', va='center', fontsize=9)
plt.tight_layout()
plt.show()

######### Paso 10 -- Analisis descriptivo y graficos #########
# Monto total por transaccion
df['total'] = df['quantity'] * df['price']

# Estadisticas descriptivas con skewness y coeficiente de variacion
desc = df[['quantity', 'price', 'total']].describe().round(2)
desc.loc['skewness'] = df[['quantity', 'price', 'total']].skew().round(2)
desc.loc['cv_%'] = (df[['quantity', 'price', 'total']].std() /
                    df[['quantity', 'price', 'total']].mean() * 100).round(1)
desc

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for i, col in enumerate(['price', 'quantity', 'total']):
    data = df[col].dropna()
    axes[i].hist(data, bins=40, color='#5c85d6', edgecolor='white', alpha=0.85)
    axes[i].axvline(data.mean(), color='#c62828', ls='-', lw=2,
                    label=f'Media={data.mean():.0f}')
    axes[i].axvline(data.median(), color='#2e7d32', ls='--', lw=2,
                    label=f'Mediana={data.median():.0f}')
    axes[i].set_title(col, fontweight='bold')
    axes[i].set_ylabel('Frecuencia')
    axes[i].legend(fontsize=8)
plt.suptitle('Distribucion de variables numericas', fontweight='bold')
plt.tight_layout()
plt.show()

df_ts = df.set_index('transaction_date').resample('ME')['total'].sum()

print(f'Mes con mas ventas:   {df_ts.idxmax().strftime("%Y-%m")} (${df_ts.max():,.0f})')
print(f'Mes con menos ventas: {df_ts.idxmin().strftime("%Y-%m")} (${df_ts.min():,.0f})')

fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(df_ts.index, df_ts.values, color='#1565c0', lw=2, marker='o', markersize=4)
ax.fill_between(df_ts.index, df_ts.values, alpha=0.12, color='#1565c0')
ax.set_title('Monto total por mes', fontweight='bold')
ax.set_ylabel('Monto ($)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

########### Paso 11 -- Categorias y correlaciones ########### 

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
for i, col in enumerate(['product_name', 'payment_method', 'transaction_status']):
    freq = df[col].value_counts()
    bars = axes[i].bar(freq.index, freq.values,
                       color=sns.color_palette('muted', len(freq)), edgecolor='white')
    axes[i].set_title(col.replace('_', ' ').title(), fontweight='bold')
    axes[i].tick_params(axis='x', rotation=30)
    for bar, v in zip(bars, freq.values):
        axes[i].text(bar.get_x() + bar.get_width()/2, v + len(df)*0.003,
                     f'{v:,}', ha='center', fontsize=8)
plt.suptitle('Distribucion de variables categoricas', fontweight='bold', fontsize=13)
plt.tight_layout()
plt.show()

print('Precio promedio por producto:')
pivot = df.groupby('product_name')['price'].agg(['mean', 'median', 'count'])
pivot.columns = ['Media', 'Mediana', 'Transacciones']
display(pivot.sort_values('Media', ascending=False).round(2))

print('\nMonto total por metodo de pago:')
por_metodo = df.groupby('payment_method')['total'].agg(['sum', 'mean', 'count'])
por_metodo.columns = ['Total', 'Promedio', 'Transacciones']
display(por_metodo.sort_values('Total', ascending=False).round(2))

print('\nTransacciones por estado:')
por_status = df.groupby('transaction_status')['total'].agg(['sum', 'mean', 'count'])
por_status.columns = ['Total', 'Promedio', 'Transacciones']
por_status['% del total'] = (por_status['Transacciones'] / len(df) * 100).round(1)
display(por_status.sort_values('Transacciones', ascending=False).round(2))

corr = df[['quantity', 'price', 'total']].corr()

fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdYlGn', center=0,
            square=True, linewidths=0.5, ax=ax)
ax.set_title('Mapa de correlaciones', fontweight='bold')
plt.tight_layout()
plt.show()

# Interpretacion
for i in range(len(corr.columns)):
    for j in range(i+1, len(corr.columns)):
        r = corr.iloc[i, j]
        c1, c2 = corr.columns[i], corr.columns[j]
        if abs(r) > 0.7:
            tipo = 'fuerte positiva' if r > 0 else 'fuerte negativa'
        elif abs(r) > 0.4:
            tipo = 'moderada'
        else:
            tipo = 'debil'
        print(f'{c1} vs {c2}: r = {r:.2f} -> correlacion {tipo}')

######### Paso 12 -- Exportacion ######### 
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
nombre = f'dataset_limpio_{timestamp}.csv'

try:
    carpeta = '.'
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, nombre)
    df.to_csv(ruta, index=False, encoding='utf-8-sig')
except Exception:
    ruta = nombre
    df.to_csv(ruta, index=False, encoding='utf-8-sig')

tam_kb = os.path.getsize(ruta) / 1024
print(f'Archivo exportado: {ruta}')
print(f'Tamano: {tam_kb:.1f} KB | Filas: {len(df):,} | Columnas: {len(df.columns)}')


########### Resumen del pipeline #########
resumen = pd.DataFrame({
    'Metrica': ['Filas originales', 'Filas finales', 'Filas eliminadas (duplicados)',
                'Nulos originales', 'Nulos finales', 'Completitud final'],
    'Valor': [
        f'{len(df_original):,}',
        f'{len(df):,}',
        f'{len(df_original) - len(df):,}',
        f'{df_original.isnull().sum().sum():,}',
        f'{df.isnull().sum().sum()}',
        f'{(1 - df.isnull().sum().sum() / df.size) * 100:.1f}%'
    ]
}).set_index('Metrica')
display(resumen)

print('Limpieza aplicada:')
pasos = [
    'Nombres de columnas normalizados a snake_case',
    'Filas duplicadas eliminadas',
    'Fechas imposibles tratadas (errors=coerce)',
    'Precios con "$" limpiados y convertidos a numerico',
    'Valores negativos corregidos con valor absoluto',
    'Texto categorico unificado (strip + lower + map)',
    'Productos truncados corregidos (Cof -> Coffee Machine)',
    'Nulos imputados (mediana, ffill, moda, secuencial)',
    'Outliers winsorizados al percentil 1-99',
]
for i, paso in enumerate(pasos, 1):
    print(f'  {i}. {paso}')