from utils.sanitizar import sanitizar

def obtener_divisa(user_input: str,buscar_fn) -> str:
    moneda = sanitizar(user_input)
    clase_html =  ".DFlfde.SwHCTb"
    if not moneda:
        return "Indica una moneda válida para consultar su divisa."

    try:
        response = buscar_fn(f"valor de la {moneda}",clase_html)
        if not isinstance(response, dict):
            return "Respuesta inesperada del agente de búsqueda."

        if response.get("ok"):
            datos = response.get("data")
            if datos and str(datos).strip():
                return str(datos).strip()
            return "No se encontraron datos de conversion."

        motivo = response.get("error")
        if motivo:
            return f"No se pudo obtener la divisa: {motivo}"
        return "No se pudo obtener la divisa."

    except Exception as e:
        return f"Error al consultar la divisa: {e}"

