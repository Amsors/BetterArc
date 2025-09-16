from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

def browser_init():
    chrome_options = Options()
    chrome_options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.execute_cdp_cmd('Network.enable', {})
    return driver

def input_content(browser:webdriver, locator:tuple[str,str], content:str, wait_time:float=5):
    WebDriverWait(browser,wait_time).until(EC.presence_of_element_located(locator))
    input_pos = browser.find_element(locator[0],locator[1])
    input_pos.send_keys(content)

def click_button(browser:webdriver, locator:tuple[str,str], wait_time:float=5):
    WebDriverWait(browser,wait_time).until(EC.presence_of_element_located(locator))
    input_pos = browser.find_element(locator[0],locator[1])
    input_pos.click()

def find_specific_element(browser:webdriver, locator:tuple[str,str], wait_time:float=5):
    WebDriverWait(browser,wait_time).until(EC.presence_of_element_located(locator))
    pos = browser.find_element(locator[0],locator[1])
    return pos