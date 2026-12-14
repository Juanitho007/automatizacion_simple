import re
# Importamos las funciones de lógica de negocio desde nuestro paquete de funciones
from agent_selenium import agent,cerrar_agent
from funciones_agente.obtener_precio_accion import obtener_precio_accion
from funciones_agente.obtener_clima import obtener_clima

def chatbot():
    print("Hola, soy tu asistente virtual. ¿En qué puedo ayudarte hoy?")
    print("Me puedes hacer preguntas, por ejemplo ¿cuál es el precio de una acción de Microsoft?")
    print("¿cuál es la temperatura actual en la Ciudad de México?\n")

    # Ciclo infinito para mantener el chat activo hasta que el usuario decida salir
    while True:
        try:
            # Obtener y limpiar espacios en blanco del input del usuario
            user_input = input("--> ").strip()
            if not user_input:
                continue
            
            # Comprobar si el usuario desea finalizar la conversación
            if user_input.lower() in ["salir", "exit", "quit", "adiós", "adios"]:
                print(">>> ¡Hasta luego!")
                cerrar_agent()
                break

            # Reglas para detectar intención de precio de acción (mejoradas)
            # Buscamos patrones como "precio de apple", "accion de tesla", etc.
            stock_match = re.search(r"(?:precio|stock|acción|accion)\s+(?:de\s+)?(?:la\s+|el\s+)?(?:acción\s+|accion\s+)?(?:de\s+)?([\w\s]+)", user_input, re.IGNORECASE)
            
            # Reglas para detectar intención de clima
            # Buscamos patrones como "clima en oaxaca", "temperatura de madrid", etc.
            weather_match = re.search(r"(?:temperatura|clima|tiempo)\s+(?:(?:en|de)\s+)?([\w\s?]+)", user_input, re.IGNORECASE)

            # Caso 1: El usuario pregunta por acciones
            if stock_match:
                # El agente espera (driver, user_input). Pasamos None como driver en esta versión simple.
                data = obtener_precio_accion(user_input, agent)
                if data:
                    print(f">>>El valor de la acción de {data.get('empresa')}({data.get('ticker')}) es de {data.get('precio')}{data.get('moneda')}")
                else:
                    print(">>> Lo siento, no pude encontrar el precio de la acción.")
            
            # Caso 2: El usuario pregunta por el clima
            elif weather_match:
                # El agente espera (driver, user_input)
                temp = obtener_clima(user_input,agent)
                if temp:
                    print(f">>> Es de: {temp}ºC")
                else:
                    print(">>> Lo siento, no pude obtener el clima.")
            
            # Caso 3: No se detecta ninguna intención conocida
            else:
                print(">>> No estoy seguro de cómo ayudarte con eso. Prueba preguntando por el precio de una acción o el clima en una ciudad.")

        except KeyboardInterrupt:
            # Capturar Ctrl+C para salir elegantemente
            print("\n>>> ¡Hasta luego!")
            cerrar_agent()
            break
        except Exception as e:
            # Capturar cualquier otro error inesperado para evitar que el programa se cierre
            print(f">>> Ocurrió un error: {e}")

# Punto de entrada principal del script
if __name__ == "__main__":
    chatbot()