from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import random
import time

def unfollow_user(use_driver: WebDriver, username: str):

    use_driver.get(f"https://www.instragram.com/{username}/")
    time.sleep(4)

    try:
        button_following = WebDriverWait(use_driver, 6).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Siguiendo')]"))
        )
        button_following.click()

        button_unfollow = WebDriverWait(use_driver, 6).until(
            EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Dejar de seguir')]"))
        )
        button_unfollow.click()
    except Exception as e:
        print(f"Ha ocurrido un error a la hora de dejar de seguir a {username}: {e}")

def execute_followings(use_driver: WebDriver, followers_list: list, following_list: list, white_list: list, limit: int):

    traitors = set(following_list) - set(followers_list) 
    eliminated_today = 0

    for traitor in traitors:
        if eliminated_today >= limit:
            break
        if traitor in white_list:
            continue

        try:
            unfollow_user(use_driver, traitor)
            eliminated_today += 1

            time_wait = random.randint(20, 40)
            time.sleep(time_wait)
        
        except Exception as e:
            print(f"Error con {traitor}: {e}")