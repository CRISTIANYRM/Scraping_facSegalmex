import pdfplumber
import pandas as pd

ruta = "MAT_Print.8JBP.02.NEF.pdf"

with pdfplumber.open(ruta) as pdf:
    tablas = []
    for page in pdf.pages:
        for table in page.extract_tables():
            df = pd.DataFrame(table[1:], columns=table[0])
            tablas.append(df)

# Guardar todas las tablas en un solo archivo JSON
datos = pd.concat(tablas, ignore_index=True)
datos.to_json("Segalmex_finanzas.json", orient="records", lines=True)

print("Tablas extraídas y guardadas en Segalmex_finanzas.json")
