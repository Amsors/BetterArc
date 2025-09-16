# import selenium.common

from Authentication import *
import re
import time

from FileOperation import output_file

cas_check_cnt=0
# def is_need_cas(browser:webdriver)->bool:
#     global cas_check_cnt
#     cas_check_cnt+=1
#     print("第 {} 次检测是否需要登录".format(cas_check_cnt))
#     if cas_check_cnt!=1 :
#         time.sleep(SLEEP_TIME_FOR_CAS_CHECK)
#     url_erke = "https://young.ustc.edu.cn/login/sc-wisdom-group-learning/myproject/SignUp"
#     # browser=webdriver.Chrome()
#     browser.get(url_erke)
#     try:
#         element = browser.find_element(By.XPATH, "//*[contains(text(), '统一身份认证')]")
#         return True
#     except selenium.common.NoSuchElementException:
#         return False

def login(browser:webdriver):
        login_to_ustc_erke(browser)
        print("已登录，等待中")

def simulate_get_list(browser: webdriver):
    login(browser)
    browser.get("https://young.ustc.edu.cn/login/sc-wisdom-group-learning/myproject/SignUp")
    print("已跳转二课平台，等待中")
    time.sleep(1)
    click_button(browser, (By.XPATH, "//span[contains(text(),'报名中')]/.."))
    click_button(browser, (By.XPATH, "//div[contains(@title,'条/页')]/../.."))
    activity_sum_element=find_specific_element(browser, (By.CLASS_NAME, "ant-pagination-total-text"))
    activity_sum_text=activity_sum_element.text
    activity_sum_str= re.search(r'共(\d+)条', activity_sum_text).group(1)

    click_button(browser, (By.XPATH, "//li[contains(text(),'400')]"))
    time.sleep(SLEEP_TIME_FOR_EACH_ACTIVITY * int(activity_sum_str) + 1)

def parser_network_respond(driver: webdriver):
    responses = get_network_responses(driver)
    enrollment_response_list:list=[]
    personlabel_response_list:list=[]
    modulelabel_response_list:list=[]
    for resp in responses:
        # print(f"URL: {resp['url']}")
        if resp['type'] == 'XHR':
            if "enrolmentList?" in resp['url']:
                body = get_response_body(driver, resp['requestId'])
                if body:
                    enrollment_response_list.append(body)
            if "queryTreeList" in resp['url']:
                body = get_response_body(driver, resp['requestId'])
                if body:
                    personlabel_response_list.append(body)
            if "queryListLabel" in resp['url']:
                body = get_response_body(driver, resp['requestId'])
                if body:
                    modulelabel_response_list.append(body)
    responses.clear()
    output_file(enrollment_response_list, "enrollment")
    output_file(personlabel_response_list, "personlabel")
    output_file(modulelabel_response_list, "modulelabel")