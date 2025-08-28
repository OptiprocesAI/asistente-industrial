import pandas as pd

# Asumimos que tienes el archivo CSV en una carpeta 'data' dentro de tu proyecto
DATA_PATH = "data/gt_full.csv"

def get_latest_data():
    """
    Simula la obtención de los datos más recientes de los sensores de la planta.
    Lee la última fila del archivo CSV.
    """
    try:
        df = pd.read_csv(DATA_PATH)
        latest_readings = df.iloc[-1].to_dict() # Convierte la última fila a un diccionario
        return latest_readings
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo de datos en {DATA_PATH}")
        return None

def get_feature_importance():
    """
    Simula la obtención de la importancia de las características del modelo de CO.
    En un caso real, esto se cargaría de un archivo o del modelo guardado.
    Por ahora, lo definimos directamente aquí.
    """
    # Estos son los resultados que tu modelo ya te dio.
    # ¡Asegúrate de poner aquí los tuyos!
    importance = {
        'TIT': 0.45,
        'AFDP': 0.25,
        'CDP': 0.15,
        'TET': 0.10,
        'AT': 0.05
        # ... y las demás variables
    }
    return importance

# --- Ejemplo de cómo usar estas funciones ---
if __name__ == "__main__":
    print("--- Probando el Simulador de Back-end ---")
    
    latest_data = get_latest_data()
    if latest_data:
        print("\nÚltima lectura de sensores:")
        print(f"  Temperatura de Entrada (TIT): {latest_data.get('TIT', 'N/A'):.2f} °C")
        print(f"  Presión Dif. Filtro (AFDP): {latest_data.get('AFDP', 'N/A'):.2f} mbar")

    importances = get_feature_importance()
    if importances:
        print("\nImportancia de variables para emisiones de CO:")
        # Ordenamos para mostrar las más importantes primero
        sorted_importances = sorted(importances.items(), key=lambda item: item[1], reverse=True)
        for var, imp in sorted_importances:
            print(f"  - {var}: {imp:.2%}")