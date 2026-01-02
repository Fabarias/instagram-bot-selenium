from selenium import webdriver
from navigation import login
from extraction import get_list
from actions import execute_followings
from config import load_config
from selenium.webdriver.chrome.options import Options

def main():
    
    config = load_config('config.json', 'r')

    username = config["credentials"]["username"]
    password = config["credentials"]["password"]
    white_list = config["whitelist"]
    limit = config["preferences"]["daily_limit"]

    options = Options()
    options.add_argument("--lang=es")

    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')

    options.add_argument('log-level=3')

    driver = webdriver.Chrome(options=options)
    try:
        login(driver, username, password)

        followers_list = get_list(driver, 'followers')
        followings_list = get_list(driver, 'following')

        execute_followings(driver, followers_list, followings_list, white_list, limit)
    except Exception as e:
        print(f"Ha ocurrido un error: {e}")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()