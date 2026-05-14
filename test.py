from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, math 
import os

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

try: 
    link = "http://suninjuly.github.io/explicit_wait2.html"
    browser = webdriver.Chrome()
    browser.get(link)
    button = WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), '$100'))
    browser.find_element(By.TAG_NAME, 'button').click()
    # new_window = browser.window_handles[1]
    # browser.switch_to.window(new_window)
    # # alert = browser.switch_to.alert
    # # alert.accept()
    s =  browser.find_element(By.ID, 'input_value').text
    y = calc(s)
    s =  browser.find_element(By.ID, 'answer')
    s.send_keys(y)



    # s = browser.find_element(By.ID, 'input_value')
    # s.send_keys('Jq')
    # s = browser.find_element(By.NAME, 'lastname')
    # s.send_keys('Jq')
    # s = browser.find_element(By.NAME, 'email')
    # s.send_keys('Jq')

    # dir = os.path.abspath('ls.txt')
    # inp = browser.find_element(By.NAME, 'file')
    # inp.send_keys(dir)
    
    button = browser.find_element(By.CSS_SELECTOR, "button#solve")
    button.click()


finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()