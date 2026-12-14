from utils.sanitizar import sanitizar
from bs4 import BeautifulSoup

def limpiar_accion_html(html_str: str) -> dict:
    soup = BeautifulSoup(html_str, "html.parser")

    precio_tag = soup.find("span", attrs={"jsname": "L3mUVe"}) or soup.find("span", class_="uRbih")
    moneda_tag = soup.find("span", attrs={"jsname": "T3Us2d"}) or soup.find("span", class_="knFDje")
    ticker_tag = soup.find(attrs={"data-attrid": "subtitle"})
    titulo_tag = soup.find(attrs={"data-attrid": "title"})

    return {
        "empresa": titulo_tag.get_text(strip=True) if titulo_tag else None,
        "ticker": ticker_tag.get_text(strip=True) if ticker_tag else None,
        "precio": precio_tag.get_text(strip=True) if precio_tag else None,
        "moneda": moneda_tag.get_text(strip=True) if moneda_tag else None,
    }

def obtener_precio_accion(user_input:str, buscar_fn) -> dict | str:
    company_name = sanitizar(user_input)
    id_html =  "rcnt"
    if not company_name:
        return "Indica una compañia válida para consultar el precio de la accion."

    try:
        response = buscar_fn(f"precio accion {company_name}",id_html)
        if not isinstance(response, dict):
            return "Respuesta inesperada del agente de búsqueda."

        if response.get("ok"):
            datos = limpiar_accion_html(response.get("data"))
            if datos:
                return datos
            return "No se encontraron datos"

        motivo = response.get("error")
        if motivo:
            return f"No se pudo obtener el precio de la accion: {motivo}"
        return "No se pudo obtener el precio de la accion."

    except Exception as e:
        return f"Error al consultar el precio de la accion: {e}"
