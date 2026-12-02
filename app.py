"""Exemplo de automação web com Selenium.

Abre a página de demonstração do reCAPTCHA v2, espera o widget ficar
clicável e clica nele. Serve para estudar esperas explícitas e
localização de elementos dentro de iframes.
"""

import argparse

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

DEMO_URL = "https://2captcha.com/pt/demo/recaptcha-v2"
TIMEOUT_S = 10


def criar_driver(headless: bool) -> webdriver.Chrome:
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    # Selenium 4.6+ baixa o ChromeDriver compatível sozinho (Selenium Manager)
    return webdriver.Chrome(options=options)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="roda sem abrir janela")
    args = parser.parse_args()

    driver = criar_driver(args.headless)
    try:
        driver.get(DEMO_URL)
        wait = WebDriverWait(driver, TIMEOUT_S)

        # O checkbox do reCAPTCHA fica dentro de um iframe
        wait.until(EC.frame_to_be_available_and_switch_to_it(
            (By.CSS_SELECTOR, "iframe[title='reCAPTCHA']")
        ))
        checkbox = wait.until(EC.element_to_be_clickable((By.ID, "recaptcha-anchor")))
        checkbox.click()
        print("Checkbox do reCAPTCHA clicado.")
        driver.switch_to.default_content()
        if not args.headless:
            input("Pressione Enter para fechar o navegador...")
    except TimeoutException:
        print(f"O reCAPTCHA não carregou em {TIMEOUT_S}s.")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
