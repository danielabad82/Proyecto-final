# Informe explicativo del análisis de datos

## 1. Introducción
Este informe presenta el análisis exploratorio realizado sobre el conjunto de datos de automóviles, con el objetivo de comprender la estructura, calidad y relaciones entre las variables, así como identificar patrones relevantes para el negocio. Se documenta el flujo completo seguido en los notebooks, segmentando por tabla y detallando cada paso, decisión y corrección manual relevante.

---

## 2. Trim_table

**Carga y preanálisis:** Importación, limpieza básica, normalización de texto y nombres de columnas.

**Extracción de características:** Separación de modelo, cilindrada y resto del campo `Trim` usando función propia. Se comparó la columna extraída con `Engine_size` y se decidió eliminar la redundante.

**Gestión de nulos:** Se realizó un análisis detallado del número y proporción de nulos por columna, lo que permitió identificar variables redundantes y poco informativas que fueron eliminadas. Para las columnas numéricas y categóricas, se imputaron los nulos con -1 o 'Desconocido' según el tipo de dato, asegurando que los valores faltantes no distorsionaran el análisis. Las dimensiones físicas (`Width`, `Height`, `Length`) se imputaron por grupo de `Genmodel_ID` utilizando técnicas de propagación (`ffill` y `bfill`), aprovechando la similitud entre modelos para completar la información de manera coherente. Este proceso garantizó la máxima conservación de registros útiles y la trazabilidad de las imputaciones realizadas.

**Análisis de variables categóricas:** Se analizaron los valores únicos y la distribución de las principales variables categóricas (Maker, Genmodel, Bodytype, Fuel_type, Gearbox). Se observó una alta concentración de registros en ciertas marcas y modelos, reflejando la estructura del mercado nacional. El análisis permitió detectar categorías poco frecuentes y posibles errores de codificación, que se corrigieron en la limpieza.

**Estadística descriptiva:** Se calcularon los principales estadísticos (media, mediana, desviación estándar, mínimo y máximo) para variables como Engine_size, Power y dimensiones físicas. Los resultados muestran una dispersión moderada y la presencia de valores extremos, coherente con la variedad de modelos y versiones presentes en el dataset. Este análisis permitió validar la calidad de los datos y orientar la imputación de nulos y la gestión de outliers.

**Visualización:** Se analizaron los histogramas y boxplots de las variables numéricas, observando distribuciones asimétricas y presencia de valores extremos en Engine_size y Power. La mayoría de las variables presentan sesgo hacia valores bajos, típico en el mercado de vehículos utilitarios. Los gráficos permitieron identificar patrones y rangos frecuentes, así como posibles outliers.

**Outliers:** El análisis por IQR mostró la presencia de valores atípicos en Engine_size, Power y dimensiones físicas. Se decidió no eliminar estos outliers, ya que reflejan la diversidad real del mercado y aportan información relevante sobre modelos menos comunes o versiones especiales.

**Correlación:** Se calcula la matriz de correlación entre las variables numéricas para identificar relaciones lineales significativas. El objetivo es detectar posibles dependencias entre dimensiones físicas, cilindrada, potencia y otras variables técnicas. Se utiliza el método de correlación de Pearson y se visualiza la matriz para facilitar la interpretación. Las correlaciones más altas se observan entre dimensiones físicas (Width, Height, Length), y entre Engine_size y Power, lo que confirma la coherencia técnica de los datos.  
![Matriz de correlación](jupyters/fig_correlacion_trim_table.png)

Se guarda el resultado de todo el proceso en el archivo: Trim_table_proces.xlsx
---

## 3. Ad_table

**Carga y preanálisis:** Importación, conversión de tipos, limpieza de nombres y columnas.

**Eliminación de columnas irrelevantes:** Documentación de criterios y decisión de mantener solo variables relevantes.

**Gestión de nulos:** Se realizó un análisis exhaustivo del número y porcentaje de nulos por columna, aplicando una estrategia modular de imputación. Los nulos en columnas numéricas y categóricas se imputaron con -1 o 'Desconocido', diferenciando claramente los valores faltantes. Las dimensiones físicas se imputaron por grupo de `Genmodel_ID`, aprovechando la información de modelos similares. Además, se llevó a cabo una revisión manual de casos especiales, corrigiendo errores de codificación y reasignando valores en función de la marca y el modelo, lo que permitió mejorar la calidad y coherencia del dataset final.

**Corrección manual tras gestión de nulos:**
- Tras analizar la variedad de modelos (`Genmodel_ID`) y la baja proporción de nulos en las columnas categóricas, se decidió imputar los valores nulos de 'Bodytype', 'Fuel_type' y 'Gearbox' con el string 'Desconocido'.
- Para 'Bodytype', se intentó primero imputar 'Combi Van' cuando Seat_num o Door_num era -1, pero dada la alta variedad de Genmodel_ID y la falta de patrón claro, se optó por 'Desconocido' para el resto de nulos.
- Se detectaron registros con Bodytype 'Manual' y se corrigieron asignando el tipo correcto según el modelo (Talento, Vivaro, Crossland X).
- Se realizó una revisión manual de Genmodel imputados como 'Combi Van' y se reasignó el valor correcto según marca/modelo, garantizando la calidad final del dataset.

**Análisis de variables categóricas:** Se analizaron los valores únicos y la distribución de las principales variables categóricas (Maker, Genmodel, Bodytype, Fuel_type, Gearbox) en los anuncios. Se observó una concentración de registros en ciertas marcas y tipos de carrocería, lo que refleja la demanda del mercado. El análisis permitió identificar categorías poco frecuentes y errores de codificación, que se corrigieron durante la limpieza y la imputación manual.

**Estadística descriptiva:** Se calcularon los principales estadísticos (media, mediana, desviación estándar, mínimo y máximo) para variables como Engine_size, Power y dimensiones físicas. Los resultados muestran una dispersión amplia y la presencia de valores extremos, coherente con la variedad de vehículos anunciados, desde utilitarios hasta comerciales y premium. Este análisis ayudó a validar la calidad de los datos y a orientar la imputación de nulos y la gestión de outliers.

**Visualización:** El análisis de histogramas y boxplots reveló distribuciones con sesgo y presencia de valores extremos en variables como Engine_size y Power. Se observó que la mayoría de los anuncios corresponden a vehículos de gama media y baja, con algunos registros de modelos premium o comerciales que explican los outliers detectados.

**Outliers:** El análisis por IQR identificó valores atípicos en Engine_size, Power y dimensiones físicas. Estos outliers se mantuvieron en el dataset, ya que representan casos reales de vehículos especiales, comerciales o de alta gama, y su exclusión podría sesgar el análisis del mercado.

**Correlación:** Se calcula la matriz de correlación entre variables numéricas para analizar la relación entre características técnicas y atributos de los anuncios. El objetivo es identificar si existen dependencias entre dimensiones físicas, potencia, cilindrada y otras variables relevantes. Se emplea el método de Pearson y se interpreta la matriz para detectar patrones. Las correlaciones más destacadas se dan entre Engine_size y Power, y entre dimensiones físicas, lo que ayuda a validar la consistencia de los datos tras la imputación y corrección manual.  
![Matriz de correlación](jupyters/fig_correlacion_ad_table.png)

Se guarda el resultado de todo el proceso en el archivo: Ad_table_proces.xlsx
---


## 4. Price_table + Sales_table (tabla combinada)

**Carga y transformación:**
- Se transforma Sales_table a formato largo para que cada fila represente un modelo y año concreto.
- Se realiza el merge final por `Genmodel_ID` y `Year` para asegurar la integridad de las ventas originales.
- Se seleccionan y normalizan las columnas clave: Maker, Genmodel, Genmodel_ID, Year, Entry_price, Ventas.
- Se convierten los tipos y se normaliza el texto.


**Gestión de nulos:**
- Year: se imputa solo si es necesario, pero normalmente no hay nulos tras el merge largo.
- Entry_price: los nulos se dejan como NaN (vacío) para no distorsionar el KPI de precio medio; se recomienda excluir los vacíos en el análisis en Power BI.
- Maker y Genmodel: los nulos se rellenan usando la tabla de referencia Basic_table.csv, garantizando que no queden vacíos en estas columnas clave. Este paso se realiza justo antes de la exportación final, mejorando la calidad y completitud del dataset para Power BI.
- Ventas: los nulos se imputan como 0.

**Validación:**
- Se valida que las sumas de ventas por año coinciden entre la tabla original y la combinada.

**Exportación:**
- El DataFrame final se exporta como `Price_Sales_comb_proces.xlsx` para su uso directo en Power BI.

Esta tabla combinada queda lista para análisis y visualización avanzada en Power BI.

----

## 5. Conclusiones
El análisis realizado proporciona una visión clara de la calidad y estructura de los datos, así como de las relaciones clave entre variables. Los resultados obtenidos servirán de base para futuros modelos predictivos y para la toma de decisiones en el ámbito del negocio automovilístico. Las tabla quedan listas para exportar y analizar en Power BI


## 6. Principales hallazgos del análisis
A partir del dashboard en Power BI:

- **Marcas líderes en ventas de coches nuevos (2001–2020):**  
  Volkswagen, Ford y Vauxhall concentran la mayor cuota de ventas en el periodo analizado.  
  *Insight:* Estas marcas dominan el mercado británico en segmentos generalistas.

- **Relación con anuncios de segunda mano:**  
  Las marcas más vendidas también son las más anunciadas en el mercado de segunda mano, lo que indica alta rotación y liquidez en estos fabricantes.  
  *Ejemplo:* Volkswagen y Ford aparecen en el top tanto en ventas como en anuncios.

- **Distribución por tipo de carrocería:**  
  Predominio de hatchbacks y SUV en anuncios, mientras que en ventas históricas los hatchbacks lideran.  
  **Importante:** La categoría SUV, de aparición relativamente reciente en el mercado (a partir de la década de 2000), ha escalado posiciones rápidamente en los anuncios de segunda mano, reflejando su creciente popularidad y demanda en los últimos años.  
  *Nota:* Se creó la categoría “Desconocido” para imputar nulos y evitar sesgos visuales.

- **Análisis por tipo de combustible:**  
  Gasolina y diésel son los combustibles predominantes en coches nuevos entre 2001 y 2020, representando la mayoría de las ventas. Los híbridos y eléctricos aparecen de forma marginal en los primeros años, pero muestran un crecimiento sostenido a partir de la segunda mitad de la década de 2010.  
  En anuncios de segunda mano, la tendencia es similar: gasolina y diésel dominan ampliamente, mientras que híbridos y eléctricos tienen presencia muy baja, lo que refleja su reciente incorporación al parque automovilístico.  
  *Insight:* El aumento de híbridos enchufables y eléctricos indica una transición hacia tecnologías más sostenibles, aunque todavía no impacta significativamente en el mercado de usados.

- **Agrupación de fabricantes minoritarios:**  
  Se agruparon marcas con menos de 100 anuncios bajo “Otros” para mejorar la legibilidad del gráfico.

- **Tendencias temporales:**  
  Las ventas de coches nuevos muestran caída a partir de 2017, mientras que los anuncios de segunda mano se mantienen estables.  
  **Importante:** La bajada significativa de anuncios en 2019 y 2020 puede estar relacionada con la pandemia mundial por COVID-19, que afectó la actividad económica y la compraventa de vehículos.

**Visualización recomendada:**  
(jupyters/Pantallazo_dashboard.jpg)

---

### Nota sobre tablas adicionales para el análisis en Power BI
Aunque la tabla `Basic_table.csv` no fue utilizada en el tratamiento en Python, se empleó en Power BI para completar campos clave como `Maker` y `Genmodel`, y facilitar la creación de relaciones entre tablas.
Para mejorar la visualización y el análisis, se crearon dos tablas complementarias:  
- **Combustible_referenciado:** agrupa los tipos de combustible en categorías homogéneas (Gasolina, Diésel, Híbrido, Híbrido enchufable, Gas y Otros), permitiendo usar un único segmentador para coches nuevos y de segunda mano.  
- **Ventas_por_año:** tabla derivada que facilita el cálculo de KPIs y porcentajes por año, utilizada en gráficos y tooltips del dashboard.

---

## 7. Nota sobre el cálculo de porcentajes en Power BI
En el dashboard, los porcentajes pueden variar según el contexto del segmentador. Esto ocurre porque:

- **Porcentaje respecto al total filtrado:**  
  Se calcula sobre el total de ventas del rango de años seleccionado.  
  *Ejemplo:* Si seleccionas 2001–2020, Ford en 2001 representa el 0,70% del total de esos 20 años. Si cambias el rango a 2001–2015, el mismo valor de ventas para 2001 ahora representa el 0,98%, porque el total del periodo es menor.  
  Este comportamiento es correcto y refleja la proporción dentro del conjunto filtrado.

- **Porcentaje respecto al total del año:**  
  Se calcula sobre el total de ventas del año específico, sin importar el rango del segmentador. Así, Ford en 2001 siempre tendrá el mismo porcentaje respecto al total de 2001, aunque cambies el rango.

**Interpretación:**  
- El primer enfoque es útil para análisis globales por periodos.  
- El segundo es ideal para comparar marcas dentro de un año concreto.

---

## 8. Conclusiones orientadas a negocio
- Las marcas líderes en ventas históricas son también las más presentes en el mercado de segunda mano, lo que refuerza su valor residual y atractivo para compradores.  
- La correlación entre Engine_size, Power y Price indica que los modelos más potentes son también los más caros, lo que puede guiar estrategias de segmentación.  
- La caída en ventas nuevas y estabilidad en anuncios usados sugiere oportunidad para negocios de remarketing y financiación de vehículos de segunda mano.  
- La reducción de anuncios en 2019 y 2020, probablemente vinculada a la pandemia, muestra cómo factores externos pueden impactar la dinámica del mercado.  
- El ascenso rápido de los SUV indica una tendencia clara hacia vehículos más grandes y versátiles, lo que puede influir en estrategias de marketing y oferta de productos.  
- El crecimiento de híbridos y eléctricos, aunque aún limitado, señala una oportunidad futura para adaptar la oferta y servicios hacia tecnologías más sostenibles.


## 9. Referencias
- Los datos fueron obtenidos desde: https://www.kaggle.com/datasets/jockeroika/cars-dataset