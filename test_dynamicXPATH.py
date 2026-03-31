import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.guvi.in/")
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_dynamic_liveclasses(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"((//p[text()='LIVE Classes']/parent::div)[1])")
    #find the first child element
    driver.find_element(By.XPATH,"(((//p[text()='LIVE Classes']/parent::div)[1])/child::*)[1]").click()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"(//p[text()='LIVE Classes'])[1]/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings
    siblings=driver.find_elements(By.XPATH,"(//p[text()='LIVE Classes'])[1]/following-sibling::*")
    print("siblings_count:",len(siblings))
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"(//p[text()='LIVE Classes'])[1]/preceding::*")
    print("preceding_count:",len(preceding))
