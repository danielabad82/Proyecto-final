import pandas as pd
import numpy as np
from IPython.display import display


def eda_preliminar(df):
    from IPython.display import display
    print('--- Muestra aleatoria de 5 filas ---')
    display(df.sample(5))
    print('----------------')
    print('INFO')
    display(df.info())
    print('----------------')
    print('NULOS (%) por columna')
    display((df.isnull().sum()/df.shape[0]*100).round(2).to_frame('% Nulos'))
    print('----------------')
    print('DUPLICADOS')
    print(df.duplicated().sum())
    print('----------------')
    print('VALUE COUNTS')
    for col in df.select_dtypes(include='O').columns:
        print(f"Columna: {col}")
        display(df[col].value_counts().to_frame('Frecuencia'))
        print('-------------------------')

def limpiar_columna_fecha(df, columna='date'):
    """
    Limpia y transforma una columna de fechas con meses en español, creando columnas 'month' y 'year' como enteros.
    """
    meses_es = {
        'enero': '01', 'febrero': '02', 'marzo': '03', 'abril': '04', 'mayo': '05', 'junio': '06',
        'julio': '07', 'agosto': '08', 'septiembre': '09', 'octubre': '10', 'noviembre': '11', 'diciembre': '12'
    }
    def traducir_fecha(fecha):
        if isinstance(fecha, pd.Timestamp) or pd.isnull(fecha):
            return fecha
        partes = str(fecha).split('-')
        if len(partes) == 3:
            dia, mes, año = partes
            mes_num = meses_es.get(mes.lower())
            if mes_num:
                return f'{dia}-{mes_num}-{año}'
        return fecha
    if columna in df.columns:
        df[columna] = df[columna].apply(traducir_fecha)
        df[columna] = pd.to_datetime(df[columna], format='%d-%m-%Y', errors='coerce')
        df['month'] = df[columna].dt.month.astype('Int64')
        df['year'] = df[columna].dt.year.astype('Int64')
    return df

def valores_minus(df):
    for col in df.select_dtypes(include='O').columns:
        df[col] = df[col].astype(str).str.lower().str.capitalize()
    return df

def corregir_columnas_comas(df, columnas_comas):
    for col in columnas_comas:
        df[col] = df[col].astype(str).str.replace(',', '.')
        try:
            df[col] = df[col].astype(float)
        except Exception:
            pass
    return df

def limpieza_multiple(df, columnas=None, columnas_nombres=None):
    if columnas:
        for col in columnas:
            if df[col].dtype == 'O':
                df[col] = df[col].astype(str).str.replace(' ', '_').str.replace('.', '_').str.replace('-', '_')
    if columnas_nombres:
        df.columns = [col.replace(' ', '_').replace('.', '_').replace('-', '_') if col in columnas_nombres else col for col in df.columns]
    return df

def eliminar_columna_unnamed(df):
    if 'Unnamed: 0' in df.columns:
        df = df.drop(columns=['Unnamed: 0'])
    return df

def eliminar_columna_unnamed_y_guardar(df, ruta_csv):
    if 'Unnamed: 0' in df.columns:
        df = df.drop(columns=['Unnamed: 0'])
        df.to_csv(ruta_csv, index=False)
    return df

def limpiar_nombres_columnas(df):
    """
    Elimina espacios en blanco al inicio y final de los nombres de columnas.
    """
    df.columns = df.columns.str.strip()
    return df

def limpieza_general(df):
    df = eliminar_columna_unnamed(df)
    df = limpiar_nombres_columnas(df)
    df = limpieza_multiple(df, columnas=['education', 'job'], columnas_nombres=df.columns.tolist())
    return df

def calcular_nulos(dataframe):
    numero_nulos = dataframe.isnull().sum()
    porcentaje_nulos = (dataframe.isnull().sum() / dataframe.shape[0]) * 100
    return numero_nulos, porcentaje_nulos


def mostrar_analisis_columna(dataframe, col):
    from IPython.display import display
    print(f'La distribución de la columna {col.upper()}')
    print(f'Esta columna tiene {len(dataframe[col].unique())} valores únicos')
    # Mostrar los conteos normalizados como tabla, redondeando a 2 decimales
    proporcion = dataframe[col].value_counts(normalize=True).round(2).to_frame('proporcion')
    display(proporcion)
    print('____________')
    # Mostrar estadísticos descriptivos como tabla
    display(dataframe[col].describe().to_frame('estadístico'))
    print('------------')

def analisis_general_cat(dataframe):
    col_cat = dataframe.select_dtypes(include='O').columns
    if len(col_cat) == 0:
        print('No hay columnas categóricas')
        return
    for col in col_cat:
        mostrar_analisis_columna(dataframe, col)

def mostrar_valores_unicos(df):
    print('Valores únicos por columna:')
    for col in df.columns:
        n_unicos = df[col].nunique(dropna=False)
        print(f"{col}: {n_unicos} valores únicos")
        if n_unicos <= 20:
            print(f"Valores: {df[col].unique()}")
        print('-------------------------')
