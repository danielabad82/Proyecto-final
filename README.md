# Proyecto de Limpieza y Análisis de Datos de Automóviles

## Cómo ejecutar el proyecto
1. Clona el repositorio y abre la carpeta en VS Code.
2. Instala las dependencias necesarias (pandas, numpy, matplotlib, seaborn). Puedes usar:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta los notebooks en la carpeta `jupyters/` para reproducir el análisis paso a paso.
4. Los scripts de limpieza y visualización están en la carpeta `src/` y pueden importarse desde los notebooks.


## Estructura recomendada de carpetas
- `data/`: Archivos CSV originales y archivos XLSX una vez ya han sido procesados.
- `src/`: Scripts Python para limpieza y visualización.
- `jupyters/`: Notebooks de análisis y exportación de gráficos.
- `informe_analisis.md`: Informe final con resultados y gráficos.
- `README.md`: Guía rápida del proyecto.
- `Proyecto_final.pbix`: Archivo de Power BI.
- `Claro - Azul Oceano.json`: Tema de colores.

## Requisitos
- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn
- Excel
- Power BI

---

Este proyecto realiza la limpieza, transformación y análisis exploratorio de los datos de automóviles. El flujo de trabajo y las decisiones tomadas hasta ahora se resumen a continuación:

## Estructura del proyecto
- **data/**: Archivos CSV originales.
- **src/**: Scripts de limpieza y funciones personalizadas (`sp_limpieza_proyecto.py`, `sp_visualizaciones_proyecto.py`, etc.).
- **jupyters/**: Notebooks de análisis y limpieza.

## Pasos realizados
1. **Carga de datos**
   - Se cargan los archivos CSV relevantes en DataFrames de pandas.
2. **Limpieza y conversión de tipos**
   - Se normalizan los valores de texto y se limpian los nombres de columnas.
   - Se convierten las columnas relevantes a tipo numérico usando funciones modulares.
3. **Eliminación de columnas irrelevantes**
   - Se eliminan columnas poco informativas o redundantes para centrar el análisis en variables clave.
4. **Gestión de nulos**
   - Se identifican y convierten todos los posibles nulos (`None`, '', 'nan', `<NA>`) a `np.nan`.
   - Se realiza imputación modular de nulos en columnas clave, diferenciando por tipo de variable y tabla.

   - En la tabla combinada Price+Sales, los nulos en Entry_price se dejan como NaN (vacío) para no distorsionar el KPI de precio medio; los nulos en Ventas se imputan como 0.
   - Los nulos en Maker y Genmodel se rellenan usando la tabla de referencia Basic_table.csv, garantizando que no queden vacíos en estas columnas clave. Este paso se realiza justo antes de la exportación final, mejorando la calidad y completitud del dataset para Power BI.
   - El merge final se realiza por Genmodel_ID y Year, asegurando la integridad de las ventas originales y la estructura analítica para Power BI.

---

## Limpieza y análisis por tabla

### 1. Trim_table
- Limpieza inicial y normalización de nombres de columnas y valores de texto para asegurar la coherencia del dataset.
- Extracción de características del campo `Trim`, separando modelo, cilindrada y el resto del texto mediante función propia.
- Comparación y eliminación de columnas redundantes, como `Engine_size`, tras verificar duplicidades con la nueva columna extraída.
- Conversión de tipos de datos en columnas clave para facilitar el análisis numérico y categórico.
- Imputación de nulos en columnas numéricas y categóricas utilizando -1 o 'Desconocido', según el tipo de variable.
- Imputación de dimensiones físicas (`Width`, `Height`, `Length`) por grupo de `Genmodel_ID` usando técnicas de propagación (`ffill` y `bfill`), aprovechando la similitud entre modelos.
- Análisis de variables categóricas para detectar categorías poco frecuentes y posibles errores de codificación, corrigiendo manualmente cuando fue necesario.
- Detección y resumen de outliers en variables numéricas mediante el método IQR, justificando la decisión de mantener los valores extremos por su relevancia en el mercado.
- Análisis de correlación entre variables numéricas para identificar relaciones técnicas relevantes entre dimensiones físicas, cilindrada y potencia.
- Se guarda el resultado de todo el proceso en el archivo: Trim_table_proces.xlsx
Esta tabla queda lista para su análisis y visualización en Power BI.

### 2. Ad_table
Limpieza de nombres de columnas y normalización de texto.
Conversión de tipos y extracción de características.
Eliminación de columnas poco informativas.
Imputación modular de nulos:
   - Para columnas numéricas y categóricas, se imputan con -1 o 'Desconocido'.
   - Para dimensiones físicas, se imputan por grupo de `Genmodel_ID`.
- Estrategia final de imputación de nulos:
   - Tras analizar la variedad de modelos (`Genmodel_ID`) y la baja proporción de nulos en las columnas categóricas, se decidió imputar los valores nulos de 'Bodytype', 'Fuel_type' y 'Gearbox' con el string 'Desconocido'.
   - Para 'Bodytype', se intentó primero imputar 'Combi Van' cuando Seat_num o Door_num era -1, pero dada la alta variedad de Genmodel_ID y la falta de patrón claro, se optó por 'Desconocido' para el resto de nulos.
   - Durante la gestión de nulos y la revisión de asignaciones incorrectas en la columna Bodytype, se detectaron 5 registros con el valor 'Manual'. Se corrigieron asignando el Bodytype correcto según el modelo: Talento (Combi Van), Vivaro (Combi Van), Crossland X (SUV).
   - Tras la imputación de nulos en la columna Bodytype, se asignó 'Combi Van' a varios registros basándose en la ausencia de Seat_num o Door_num. Posteriormente, se realizó una revisión manual uno por uno de los Genmodel afectados para corregir asignaciones erróneas: se identificaron modelos y marcas que no comercializan realmente vehículos tipo 'Combi Van', y se reasignó el valor 'Desconocido' o el tipo correcto según el caso. Esta depuración manual queda documentada para asegurar la trazabilidad y calidad final del dataset.
- Se guarda el resultado de todo el proceso en el archivo: Ad_table_proces.xlsx
Esta tabla queda lista para su análisis y visualización en Power BI.


### 3. Price_table + Sales_table (tabla combinada)
- Transformación de Sales_table a formato largo para que cada fila represente un modelo y año concreto.
- Merge final por `Genmodel_ID` y `Year` para asegurar la integridad de las ventas originales y facilitar el análisis por año.
- Selección y normalización de columnas clave: Maker, Genmodel, Genmodel_ID, Year, Entry_price, Ventas.
- Conversión de tipos y normalización de texto.
- Imputación de nulos:
   - Year: se imputa buscando el primer año de venta distinto de cero.
   - Entry_price: se imputa con -1 si no hay dato.
- Validación de sumas de ventas por año para asegurar la fidelidad de los datos.
- Exportación final a `Price_Sales_comb_proces.xlsx` para su uso directo en Power BI.
Esta tabla combinada queda lista para análisis y visualización avanzada en Power BI.


### Nota: Aunque  `Basic_table.csv` no fue utilizada en el tratamiento en Python, se empleó en Power BI para completar campos clave como `Maker` y `Genmodel`, y facilitar la creación de relaciones entre tablas.


### 4. Visualización y análisis en Power BI

Tras la limpieza y transformación de los datos en Python, se realizaron los siguientes pasos en Power BI para construir el dashboard y facilitar el análisis:

## Dashboard en Power BI
Se diseñó un dashboard interactivo con segmentadores por año, tipo de combustible y carrocería, además de KPIs y gráficos comparativos.

## Datos utilizados
Se partió de tres tablas en formato Excel, que fueron transformadas y limpiadas en Python antes de su carga en Power BI:

- **Trim_table_proces.xlsx**: Información técnica de modelos (dimensiones, motor, potencia).
- **Ad_table_proces.xlsx**: Datos de anuncios de segunda mano (precio, kilometraje, tipo de carrocería, combustible).
- **Price_Sales_comb_proces.xlsx**: Tabla combinada con precios y ventas históricas por modelo y año.

Estas tablas se generaron a partir de los archivos originales y se encuentran en la carpeta `data/` para su uso en Power BI.

### Tema de colores
Se aplicó un tema personalizado (`Claro - Azul Oceano.json`) para mantener coherencia visual en todo el informe.  
Para usarlo: **Power BI → Vista → Temas → Importar tema personalizado**.

### Tablas adicionales creadas para Power BI
- **Combustible_referenciado**: Tabla de referencia que agrupa los tipos de combustible en categorías homogéneas:
  - Gasolina
  - Diésel
  - Híbrido
  - Híbrido enchufable
  - Gas
  - Otros
  Esta tabla permite usar un único segmentador para coches nuevos y de segunda mano.

- **Ventas_por_año**: Tabla derivada para calcular KPIs y porcentajes por año, utilizada en gráficos y tooltips.

## Medidas DAX creadas en Power BI:
- **%Ventas por Año**: cálculo dinámico del porcentaje según el rango seleccionado en el segmentador (ALLSELECTED).
- **Kilometraje Medio**: Promedio del kilometraje en anuncios de segunda mano.
- **MostrarMensaje**: Medida auxiliar para mostrar mensajes condicionales en visualizaciones.
- **Precio Medio Anuncios**: Media del precio en anuncios de segunda mano.
- **Precio Medio Nuevo**: Media del precio de coches nuevos.
- **Total Anuncios**: Conteo total de anuncios publicados.
- **Total Anuncios Filtrados Año**: Conteo de anuncios aplicando filtros por año.
- **Total Anuncios KPI**: Medida optimizada para tarjetas KPI sin totales.
- **Total Ventas**: Suma de ventas de la tabla Price_Sales_comb_proces.


### Acciones realizadas en Power BI
- **Dashboard operativo** con:
  - Segmentadores por año y tipo de combustible.
  - Gráfico Top 10 fabricantes por ventas.
  - Gráfico de relación entre ventas nuevas y anuncios de segunda mano.
  - Distribución por tipo de carrocería y combustible.
  - Tendencias temporales (ventas y anuncios).

- **Agrupaciones para mejorar la visualización**:
  - Fabricantes con menos de 100 anuncios agrupados como “Otros”.
  - Carrocerías desconocidas agrupadas como “Desconocido”.


### Exportación del dashboard
Se exportó una imagen del dashboard para incluir en el informe y en este README.  
(jupyters/Pantallazo_dashboard.jpg)




