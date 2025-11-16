import matplotlib.pyplot as plt
import numpy as np

def visualizar_hist_box(df, cols=None):
    """
    Visualiza, para cada variable numérica de un DataFrame, el histograma y el boxplot juntos (uno al lado del otro).
    Si se pasa una lista de columnas, solo visualiza esas columnas.
    """
    if cols is None:
        cols = df.select_dtypes(include=[np.number]).columns
    n_vars = len(cols)
    fig, axes = plt.subplots(n_vars, 2, figsize=(10, 4*n_vars))
    for i, col in enumerate(cols):
        # Histograma a la izquierda
        ax_hist = axes[i, 0] if n_vars > 1 else axes[0]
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
        ax_box = axes[i, 1] if n_vars > 1 else axes[1]
        ax_box.boxplot(df[col].dropna(), vert=False, patch_artist=True, boxprops=dict(facecolor='skyblue'))
        ax_box.set_title(f'Boxplot de {col}')
        ax_box.set_xlabel('Valor')
        ax_box.set_yticks([])
    plt.tight_layout()
    plt.show()
