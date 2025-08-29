# Python Mortgage Calculator

## Descripción
Este proyecto es un script en **Python** que calcula la tabla de amortización de una hipoteca.  
A partir de un importe inicial, un pago mensual fijo, un pago extra anual y un tipo de interés mensual, el programa genera:  

- El interés calculado cada mes.  
- La deuda pendiente antes de aplicar el interés.  
- La deuda pendiente incluyendo el interés.  
- El importe pagado cada mes.  

Además de mostrar los resultados por consola, los datos se exportan en formato **CSV** utilizando la librería [pandas](https://pandas.pydata.org/).

---

## Características principales
- Variables centralizadas y fáciles de modificar.  
- Cálculo de amortización mediante bucle `while` hasta liquidar la deuda.  
- Organización del código en funciones:
  - `calculate_amortization` → realiza los cálculos y construye los datos.
  - `export_csv` → exporta los datos a un archivo CSV.  
- Exportación con encabezados y valores numéricos formateados a 2 decimales.  
- Uso de entorno virtual recomendado para mantener las dependencias aisladas.