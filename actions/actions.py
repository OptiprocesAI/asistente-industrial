from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# --- ¡LA CONEXIÓN CLAVE! ---
# Importamos las funciones que creamos en nuestro otro archivo.
import backend_simulator as backend

class ActionConsultarVariable(Action):

    def name(self) -> Text:
        # Este nombre DEBE ser idéntico al que pusimos en domain.yml
        return "action_consultar_variable"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # 1. Recuperamos la variable que el usuario pidió (guardada en el slot)
        variable_solicitada = tracker.get_slot("variable_sensor")
        print(f"Slot recuperado: '{variable_solicitada}'") # Para depuración

        if not variable_solicitada:
            dispatcher.utter_message(text="No entendí qué variable de proceso necesitas. Por favor, sé más específico (ej: TIT, AFDP, etc.).")
            return []

        # 2. Llamamos a nuestro backend para obtener los últimos datos
        datos_actuales = backend.get_latest_data()

        if not datos_actuales:
            dispatcher.utter_message(text="Lo siento, no pude obtener los datos de la planta en este momento.")
            return []
            
        # 3. Buscamos el valor y respondemos al usuario
        # Normalizamos los nombres para que coincidan (ej: "presión de descarga del compresor" -> "CDP")
        # Esta es una versión simple. Podríamos hacerla más robusta.
        # Por ahora, asumimos que la entidad es el nombre exacto de la columna (TIT, CDP, etc.)
        valor_encontrado = datos_actuales.get(variable_solicitada.upper())

        if valor_encontrado is not None:
            respuesta = f"El valor actual de {variable_solicitada.upper()} es: {valor_encontrado:.2f}"
            dispatcher.utter_message(text=respuesta)
        else:
            dispatcher.utter_message(text=f"No encontré datos para la variable '{variable_solicitada}'. ¿Está escrita correctamente?")

        return []

class ActionIdentificarClave(Action):

    def name(self) -> Text:
        return "action_identificar_clave"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # 1. Llamamos a nuestro backend para obtener la importancia de las variables
        importancias = backend.get_feature_importance()

        if not importancias:
            dispatcher.utter_message(text="Lo siento, no pude cargar el análisis de importancia del modelo.")
            return []

        # 2. Ordenamos las variables de más a menos importante
        sorted_importances = sorted(importancias.items(), key=lambda item: item[1], reverse=True)
        
        # 3. Formateamos la respuesta para el usuario
        top_variable = sorted_importances[0]
        segunda_variable = sorted_importances[1]
        
        respuesta = (f"Según el modelo, para optimizar las emisiones de CO, la variable más crítica a monitorear es "
                     f"**{top_variable[0]}** (con una importancia del {top_variable[1]:.0%}).\n"
                     f"La segunda más relevante es **{segunda_variable[0]}** ({segunda_variable[1]:.0%}).")

        dispatcher.utter_message(text=respuesta)

        return []

