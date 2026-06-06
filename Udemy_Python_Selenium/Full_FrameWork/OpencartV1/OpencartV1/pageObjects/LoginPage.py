from selenium.webdriver.common.by import By

class LoginPage:
    txt_email_xpath = "//*[@id='Email']"
    txt_password_xpath = "//*[@id='Password']"
    btn_login_xpath = "//button[normalize-space()='Log in']"
    msg_myaccount_xpath = "//a[text()='My account']"

    def __init__(self, driver):
        self.driver = driver

    def setEmail(self, email):
        self.driver.find_element(By.XPATH, self.txt_email_xpath).send_keys(email)

    def setPassword(self, pwd):
        self.driver.find_element(By.XPATH, self.txt_password_xpath).send_keys(pwd)

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.btn_login_xpath).click()

    def isMyAccountPageExists(self):
        try:
            return self.driver.find_element(By.XPATH, self.msg_myaccount_xpath).is_displayed()
        except:
            return False
