# import time
# from selenium import webdriver

# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https:/')
# time.sleep(2)

# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get("https://www.amazon.in/")
# time.sleep(3)
#
# driver.find_element('xpath','//a[text() = "Bestsellers"]').click()
# time.sleep(3)
#
#
# # x = []
# # def add():
# #     x.append(len(x))
# # add()
# # add()
# # print(x)
#
# # x = 10
# # def test():
# #     x = 5
# #     return x
# # x = test() + x
# # print(x)



import time
from selenium import webdriver


opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach" , True)

driver = webdriver.Chrome(opts)

driver.get('https://myntra.com/')
time.sleep(2)

# driver.find_elements('xpath', '//div[@class="desktop-pSearchlinks"]').click()
# time.sleep(1)

#driver.find_elements('xpath', '//div[@class="desktop-pSearchlinks"]').send_keys('adidas')
driver.find_elements('xpath', '//input[@placeholder= "Search for products, brands and more"]')
time.sleep(2)

