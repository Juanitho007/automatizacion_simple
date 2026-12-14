from urllib.parse import quote_plus
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
""" options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-blink-features=AutomationControlled") """
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.execute_cdp_cmd("Network.enable", {})


def agent(input_text: str, element:str | None=None, timeout: int = 1) -> dict:
    query = quote_plus(input_text.lower().strip())
    url = f"https://www.google.com/search?q={query}"

    try:
        driver.get_log("performance")
    except Exception:
        pass

    driver.get(url)
    try:
        try:
            elemento = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, element))
            )
        except Exception:
            elemento = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.ID, element))
            )
        res=elemento.get_attribute("outerHTML")   
        if not res:
            return {
                "ok": False,
                "error": "El elemento se encontró vacío.",
            }
        return {
            "ok": True,
            "data": res,
        }
    except Exception as e:
        return {
            "ok": False,
            "error": str(e),
        }

def cerrar_agent() -> None:
    driver.quit()