import time

from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver = webdriver.Chrome(opts)

driver.get("https://www.google.com")
time.sleep(2)

driver.maximize_window()
time.sleep(2)

# driver.minimize_window()
# time.sleep(2)

driver.back()
time.sleep(3)

driver.forward()
time.sleep(2)

driver.refresh()
time.sleep(2)



