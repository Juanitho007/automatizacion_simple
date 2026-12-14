from utils.sanitizar import sanitizar
from bs4 import BeautifulSoup

def limpiar_temperatura_html(html_str: str) -> str | None:
    soup = BeautifulSoup(html_str, "html.parser")
    tag = soup.find("span", id="wob_tm")
    if not tag:
        return None
    valor = tag.get_text(strip=True)
    return valor if valor else None

def obtener_clima(user_input: str, buscar_fn) -> str:
    ubicacion = sanitizar(user_input)
    id_html =  "wob_tm"
    if not ubicacion:
        return "Indica una ubicación válida para consultar el clima."

    try:
        response = buscar_fn(f"clima {ubicacion}",id_html)
        if not isinstance(response, dict):
            return "Respuesta inesperada del agente de búsqueda."

        if response.get("ok"):
            datos = limpiar_temperatura_html(response.get("data"))

            if datos and str(datos).strip():
                return str(datos).strip()
            return "No se encontraron datos de clima para esa ubicación."

        motivo = response.get("error")
        if motivo:
            return f"No se pudo obtener el clima: {motivo}"
        return "No se pudo obtener el clima para esa ubicación."

    except Exception as e:
        return f"Error al consultar el clima: {e}"
