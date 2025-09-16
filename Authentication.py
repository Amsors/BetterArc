from BrowserOperation import *
from NetworkMonitor import *
from selenium.webdriver.common.by import By
from Configuration import *
import time

def load_usr_pwd()->tuple[str,str]:
    with open('Authentication/login.json', 'r') as file:
        data = json.load(file)
    return data["username"], data["password"]

def login_to_ustc_erke(browser:webdriver):
    url_erke = "https://young.ustc.edu.cn/login/sc-wisdom-group-learning/myproject/SignUp"
    # browser=webdriver.Chrome()
    browser.get(url_erke)

    username_and_password = load_usr_pwd()
    input_content(browser, (By.ID, "nameInput"), username_and_password[0])
    input_content(browser, (By.CSS_SELECTOR, 'input[type="password"][placeholder="请输入密码"]'),
                  username_and_password[1])
    time.sleep(1)
    click_button(browser, (By.ID, "submitBtn"))
    time.sleep(6)

def load_cookies(driver:webdriver, url:str):
    driver.get(url)

    with open('Authentication/cookies.json', 'r') as f:
        cookies = json.load(f)

    if cookies is None:
        return

    for cookie in cookies:
        if 'expiry' in cookie:
            cookie['expiry'] = int(cookie['expiry'])
        try:
            driver.add_cookie(cookie)
        except Exception as e:
            print(f"添加Cookie {cookie['name']} 时出错: {e}")

    driver.refresh()

def save_cookies(driver:webdriver):
    cookies = driver.get_cookies()
    print("成功获取Cookies:", cookies)

    with open('Authentication/cookies.json', 'w') as f:
        json.dump(cookies, f)
    print("Cookies已保存至 Authentication/cookies.json")