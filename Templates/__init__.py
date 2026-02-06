# import time
#
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# wait_obj = WebDriverWait(driver, 50)
#
# driver.get(r'C:\Users\RBC\PycharmProjects\SeleniumProject\Templates\loading.html')
#
# wait_obj.until(EC.visibility_of_element_located(("xpath", '//div[contains(text(), "FirstName")]')))
#
# driver.find_element("name", "fname").send_keys("Ligy")
# time.sleep(1)
# driver.find_element("name", "lname").send_keys("John")

# import time
#
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC, expected_conditions
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# wait = WebDriverWait(driver,15)
#
# driver.get("https://www.saucedemo.com")
# time.sleep(2)
#
# driver.find_element("id", "user-name").send_keys("standard_user")
# time.sleep(2)
# driver.find_element("id", "password").send_keys("secret_sauce")
# time.sleep(2)
#
# driver.find_element("id", "login-button").click()
#
# try:
#     wait.until(expected_conditions.visibility_of_element_located("xpath", '/span[text()='Product'))
#


import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)
#
# path = r''










