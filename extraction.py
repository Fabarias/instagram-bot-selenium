from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time, random

def get_scroll_box(use_driver: WebDriver):

    dialog_role = WebDriverWait(use_driver, 5).until(
        EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']" ))
    )
    
    scroll_box = use_driver.execute_script("""
    let sons = arguments[0].querySelectorAll('div');
    for (let i = 0; i < sons.length; i++) {
        let style = window.getComputedStyle(sons[i])
        if ((style.overflowY === 'scroll' || style.overflowY === 'auto') && (sons[i].scrollHeight > sons[i].clientHeight)) {
            return sons[i]
        }
    }
""", dialog_role)
    
    return scroll_box

def get_list(use_driver: WebDriver, type: str):
    clean_users = []

    if type == 'followers':
        xpath_button = f"//a[contains(@href, '{type}')]"
        title = "Seguidores"
    elif type == 'following':
        xpath_button = f"//a[contains(@href, '{type}')]"
        title = "Siguiendo"
    else:
        return []
    
    try:
        button_type = WebDriverWait(use_driver, 6).until(
            EC.element_to_be_clickable((By.XPATH, xpath_button))
        )
        button_type.click()

        WebDriverWait(use_driver, 6).until(
            EC.presence_of_element_located((By.XPATH, f"//div[contains(text(), '{title}')]"))
        )
        try:
            new_scroll_box = get_scroll_box(use_driver)
            altura_anterior = use_driver.execute_script("return arguments[0].scrollHeight", new_scroll_box)

            while True:
                new_scroll_box = get_scroll_box(use_driver)
                use_driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", new_scroll_box)
                time.sleep(random.uniform(2.5, 4.5))

                measure_box = get_scroll_box(use_driver)
                altura_nueva = use_driver.execute_script("return arguments[0].scrollHeight", measure_box)

                if altura_nueva != altura_anterior:
                    altura_anterior = altura_nueva
                else:
                    break

            dialog_role = use_driver.find_element(By.XPATH, "//div[@role='dialog']")
            possible_users = dialog_role.find_elements(By.TAG_NAME, 'a')

            for element in possible_users:
                text = element.text

                if text != "" and "Verificado" not in text:
                    clean_users.append(text)
            use_driver.refresh()
        
        except Exception as e:
            print(f"Ha ocurrido un error: {e}")
    
    except Exception as e:
        print(f"Ha ocurrido un error: {e}")
    
    return list(set(clean_users))
