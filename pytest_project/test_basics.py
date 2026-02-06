# def test_login():
#     print('LogIn Exceuted')
#
# def test_logout():
#     print('LogOut Exceuted')


from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get("https://demowebshop.tricentis.com")

class TestRegister:
    def test_reg(self):
        driver.find_element("xpath", '//a[text() = "Register"]').click()
        time.sleep(2)
    def test_gender(self):
        driver.find_element("id", 'gender-female').click()
        time.sleep(2)
