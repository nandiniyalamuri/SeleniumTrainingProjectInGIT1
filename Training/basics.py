import time

from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# #time.sleep(10)
#
# c_drive = webdriver.Chrome(opts)

# import time
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#


opts = webdriver.EdgeOptions()
opts.add_experimental_option("detach",True)
#time.sleep(10)

e_drive = webdriver.Edge(opts)

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# path1 = r'C:\Users\RBC\PycharmProjects\SeleniumProject\Templates\demo.html'
# # path2 = r'C:\Users\RBC\PycharmProjects\SeleniumProject\Templates\loading.html'
#
#
# #driver.find_element('xpath', '//input[@id="multipleFilesInput"]').send_keys(f'{path1}\n{path2}')
# driver.find_element('xpath', '//input[@id="multipleFilesInput"]').send_keys(path1)

import time

## upload single files

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)

path1 = r'C:\Users\RBC\PycharmProjects\SeleniumProject\Templates\demo.html'
driver.find_element('xpath', '//input[@id="singleFileInput"]').send_keys(path1)
time.sleep(2)

path2 = r'C:\Users\RBC\PycharmProjects\SeleniumProject\Templates\loading.html'
driver.find_element('xpath', '//input[@id = "singleFileInput"]').send_keys(path2)
time.sleep(2)



