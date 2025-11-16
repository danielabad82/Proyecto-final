import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualizar_hist_box(df, cols=None):
    """
    Visualiza, para cada variable numérica de un DataFrame, el histograma y el boxplot juntos (uno al lado del otro).
    Si se pasa una lista de columnas, solo visualiza esas columnas.
    """
    if cols is None:
        cols = df.select_dtypes(include=[np.number]).columns
    n_vars = len(cols)
    if n_vars == 1:
        fig, axes = plt.subplots(1, 2, figsize=(10, 4))
        col = cols[0]
        # Histograma a la izquierda
        ax_hist = axes[0]
        df[col].hist(ax=ax_hist, bins=30, color='skyblue', edgecolor='black')
        mean = df[col].mean()
        median = df[col].median()
        ax_hist.axvline(mean, color='red', linestyle='--', label='Media')
        ax_hist.axvline(median, color='green', linestyle=':', label='Mediana')
        ax_hist.set_title(f'Histograma de {col}')
        ax_hist.set_ylabel('Frecuencia')
        ax_hist.set_xlabel('Valor')
        ax_hist.legend()
        # Boxplot a la derecha (horizontal)
        ax_box = axes[1]
        ax_box.boxplot(df[col].dropna(), vert=False, patch_artist=True, boxprops=dict(facecolor='skyblue'))
        ax_box.set_title(f'Boxplot de {col}')
        ax_box.set_xlabel('Valor')
        ax_box.set_yticks([])
    else:
        fig, axes = plt.subplots(n_vars, 2, figsize=(10, 4*n_vars))
        for i, col in enumerate(cols):
            # Histograma a la izquierda
            ax_hist = axes[i, 0]
            df[col].hist(ax=ax_hist, bins=30, color='skyblue', edgecolor='black')
            mean = df[col].mean()
            median = df[col].median()
            ax_hist.axvline(mean, color='red', linestyle='--', label='Media')
            ax_hist.axvline(median, color='green', linestyle=':', label='Mediana')
            ax_hist.set_title(f'Histograma de {col}')
            ax_hist.set_ylabel('Frecuencia')
            ax_hist.set_xlabel('Valor')
            ax_hist.legend()
            # Boxplot a la derecha (horizontal)
            ax_box = axes[i, 1]
            ax_box.boxplot(df[col].dropna(), vert=False, patch_artist=True, boxprops=dict(facecolor='skyblue'))
            ax_box.set_title(f'Boxplot de {col}')
            ax_box.set_xlabel('Valor')
            ax_box.set_yticks([])
    plt.tight_layout()
    # plt.close('all') se añade para evitar la duplicación de gráficos en Jupyter Notebooks,
    # ya que si quedan figuras abiertas en memoria, Jupyter puede mostrarlas automáticamente.
    plt.close('all')
    # Solo retorna la figura, no muestra el gráfico automáticamente
    return fig

def resumen_outliers_iqr(df, cols=None):
    """
    Para cada columna numérica, calcula el número y porcentaje de outliers visuales según el criterio IQR.
    Devuelve un DataFrame resumen.
    """
    if cols is None:
        cols = df.select_dtypes(include='number').columns
    resumen = []
    for col in cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        outliers = df[col][(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
        n_outliers = outliers.count()
        porcentaje = round(n_outliers / df.shape[0] * 100, 2)
        resumen.append({
            'Columna': col,
            'N_outliers': n_outliers,
            '%_outliers': porcentaje
        })
    return pd.DataFrame(resumen)

def visualizar_correlacion(df, path_guardar=None):
    """
    Calcula y visualiza la matriz de correlación entre variables numéricas del DataFrame.
    Si se indica path_guardar, guarda la imagen en ese path.
    """
      
    corr_matrix = df.corr(numeric_only=True)
    plt.figure(figsize=(10,8))
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', square=True)
    plt.title('Matriz de correlación entre variables numéricas')
    if path_guardar:
        plt.savefig(path_guardar)
    plt.show()
    return corr_matrix