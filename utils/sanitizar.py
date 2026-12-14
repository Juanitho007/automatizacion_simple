import re
def sanitizar(name):
    reemplazos = {
        "á": "a", "à": "a", "ä": "a", "â": "a",
        "é": "e", "è": "e", "ë": "e", "ê": "e",
        "í": "i", "ì": "i", "ï": "i", "î": "i",
        "ó": "o", "ò": "o", "ö": "o", "ô": "o",
        "ú": "u", "ù": "u", "ü": "u", "û": "u",
        "ñ": "n",
    }

    texto = re.sub(
        r"[áàäâéèëêíìïîóòöôúùüûñ]",
        lambda m: reemplazos[m.group(0)],
        name.lower(),
    )

    texto = re.sub(
        r"\b(?:clima|temperatura|para|hoy|accion|precio|stock|valor|moneda|pais|el|la|los|las|de|del|en)\b",
        " ",
        texto,
    )

    texto = re.sub(r"[^\w\s-]+", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()