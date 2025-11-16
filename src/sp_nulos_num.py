import pandas as pd

def resumen_nulos_numericos(df):
    """
    Devuelve un DataFrame resumen con:
    - nombre de columna
    - tipo de dato
    - número de nulos
    - porcentaje de nulos
    Solo para columnas numéricas.
    """
    num_cols = df.select_dtypes(include=['number'])
    resumen = {
        'columna': [],
        'dtype': [],
        'n_nulos': [],
        '%_nulos': []
    }
    for col in num_cols.columns:
        n_nulos = num_cols[col].isnull().sum()
        if n_nulos > 0:
            resumen['columna'].append(col)
            resumen['dtype'].append(num_cols[col].dtype)
            resumen['n_nulos'].append(n_nulos)
            resumen['%_nulos'].append(round(num_cols[col].isnull().mean()*100, 2))
    return pd.DataFrame(resumen)
