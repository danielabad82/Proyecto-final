# Función para convertir columnas numéricas y limpiar Engine_size
import numpy as np
import pandas as pd
import re


# Función específica para este proyecto
def separar_cilindrada(trim):
    match = re.search(r'(\d\.\d)', trim)
    if match:
        cilindrada = match.group(1)
        partes = trim.split(cilindrada)
        modelo = partes[0].rstrip('_')
        resto = cilindrada + partes[1] if len(partes) > 1 else cilindrada
    else:
        modelo = trim
        resto = None
        cilindrada = None
    return pd.Series([modelo, cilindrada, resto])

def convertir_columnas_numericas(df):
    columnas_int = ['Reg_year', 'Runned_Miles', 'Price', 'Height', 'Width', 'Length', 'Seat_num', 'Door_num']
    for col in columnas_int:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')
    if 'Engin_size' in df.columns:
        df['Engin_size'] = df['Engin_size'].astype(str).str.replace('L','',regex=False).str.replace(' ','').replace('',np.nan).astype(float)
    return df


# NUEVA FUNCIÓN: Imputar nulos en Width, Height y Length por Genmodel_ID usando ffill/bfill
def imputar_dimensiones_por_genmodel(df, cols=['Width', 'Height', 'Length'], group_col='Genmodel_ID'):
    for col in cols:
        if col in df.columns and group_col in df.columns:
            df[col] = df.groupby(group_col)[col].transform(lambda x: x.ffill().bfill())
    return df

# NUEVA FUNCIÓN: Imputación definitiva de nulos en columnas clave
def imputacion_definitiva_nulos(df, cols_categoricas=['Color'], cols_numericas=['Engine_power', 'Seat_num', 'Door_num', 'Engin_size', 'Runned_Miles', 'Price', 'Height', 'Width', 'Length']):
    df.replace(['', 'nan', 'None', pd.NA], np.nan, inplace=True)
    for col in cols_categoricas:
        if col in df.columns:
            df[col] = df[col].fillna('Desconocido')
    for col in cols_numericas:
        if col in df.columns:
            df[col] = df[col].fillna(-1)
    return df