# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re

class TestloginGood(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(30)
        self.base_url = "https://google.com"
        self.verificationErrors = []
        self.accept_next_alert = True
    
    def test_login_good(self):
        driver = self.driver
        driver.get("https://yourlearningpal.com")
        driver.find_element(By.ID, "txtUser").click()
        driver.find_element(By.ID, "txtUser").clear()
        driver.find_element(By.ID, "txtUser").send_keys("test1")
        driver.find_element(By.ID, "txtPassword").click()
        driver.find_element(By.ID, "txtPassword").clear()
        driver.find_element(By.ID, "txtPassword").send_keys("Test12456")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        try:
            WebDriverWait(driver, 10).until(
                EC.url_to_be("https://www.yourlearningpal.com/dashboard/enrolled")
            )
        except Exception:
            pass
        
        try: 
            self.assertEqual("https://www.yourlearningpal.com/dashboard/enrolled", driver.current_url)
        except AssertionError as e: 
            self.verificationErrors.append(str(e))
    
    def is_element_present(self, how, what):
        try: self.driver.find_element(by=how, value=what)
        except NoSuchElementException as e: return False
        return True
    
    def is_alert_present(self):
        try: self.driver.switch_to_alert()
        except NoAlertPresentException as e: return False
        return True
    
    def close_alert_and_get_its_text(self):
        try:
            alert = self.driver.switch_to_alert()
            alert_text = alert.text
            if self.accept_next_alert:
                alert.accept()
            else:
                alert.dismiss()
            return alert_text
        finally: self.accept_next_alert = True
    
    def tearDown(self):
        self.driver.quit()
        self.assertEqual([], self.verificationErrors)

if __name__ == "__main__":
    unittest.main()
