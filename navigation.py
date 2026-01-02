from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def login(use_driver: WebDriver, username: str, password: str):

    use_driver.get("https://instagram.com")

    username_box = WebDriverWait(use_driver, 5).until(
        EC.presence_of_element_located((By.NAME, 'username'))
    )
    username_box.send_keys(username)

    password_box = WebDriverWait(use_driver, 5).until(
        EC.presence_of_element_located((By.NAME, 'password'))
    )
    password_box.send_keys(password)

    login_button = WebDriverWait(use_driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
    )
    login_button.click()

    try:
        button_not_now = WebDriverWait(use_driver, 6).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Ahora no')]"))
        )
        button_not_now.click()
    except:
        print("No aparecio el popup esperado")
    
    try:
        accept_button = WebDriverWait(use_driver, 6).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Aceptar')]"))
        )
        accept_button.click()
    except:
        print("No aparecio el popup esperado.")
    
    try:
        WebDriverWait(use_driver, 6).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(@aria-label, 'Inicio')]"))
        )
        go_to_profile(use_driver, username)

    except:
        print("No se encontro el elemento de inicio")

def go_to_profile(use_driver: WebDriver, username: str):

    use_driver.get(f"https://www.instagram.com/{username}")

    WebDriverWait(use_driver, 6).until(
        EC.presence_of_element_located((By.XPATH, f"//span[contains(text(), {username})]"))
    )