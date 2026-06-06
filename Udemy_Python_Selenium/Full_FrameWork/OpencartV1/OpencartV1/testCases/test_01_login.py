import pytest
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_Login:
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()  # Logger
    user = ReadConfig.getUseremail()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_login(self, setup): # In setup variable driver was initialized from conftest.py
        self.logger.info("******* Starting test_001_login **********")
        self.logger.debug("******* Starting test_001_login **********")

        self.driver = setup # Chrome driver is initialized here as default browser in conftest.py (@pytest.fixture())
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        'Calling Home Page objects by creating object of HomePage class'
        # self.hp = HomePage(self.driver)
        # self.hp.clickMyAccount()
        # self.hp.clickLogin()

        self.lp = LoginPage(self.driver)
        self.lp.setEmail(self.user)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()

        self.targetpage = self.lp.isMyAccountPageExists()
        if self.targetpage == True:
            self.driver.close()
            assert True
        else:
            self.driver.save_screenshot(
                os.path.abspath(os.curdir) + "\\screenshots\\" + "test_login"
            )
            self.driver.close()
            assert False

        self.logger.info("******* End of test_001_login **********")
        self.logger.info("******* End of test_001_login **********")
        self.logger.debug("******* End of test_001_login **********")

