# Predicción de alcohol en accidentes de tráfico

Este proyecto consiste en un Análisis Exploratorio de Datos (EDA) y la creación de un modelo de regresión logística para predecir si un implicado en un accidente de tráfico en Madrid da positivo en alcohol.

## Contenido

- `Untitled.ipynb`: EDA completo, limpieza de datos y visualización.
- `Untitled1.ipynb`: Entrenamiento y evaluación del modelo.
- `models.py`: Clase `AlcoholLogisticModel` encapsulada con scikit-learn.
- `test_models.py`: Script para validar la clase con datos simples.
- `README.md`: Esta descripción del proyecto.

## Tecnologías usadas

- Python
- Pandas
- Matplotlib / Seaborn
- scikit-learn
- Jupyter Notebook

## Resultado

Se logró construir un modelo predictivo con métricas razonables para detectar casos positivos en alcohol a partir de variables como la hora, el tipo de accidente, la edad, el distrito y otros factores.

## Dataset original

Dataset de accidentes de tráfico de Madrid disponible en:  
https://datos.madrid.es/egob/catalogo/300228-28-accidentes-trafico-detalle.csv
