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
    #find the first child element of the parent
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

def test_dynamic_courses(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[starts-with(text(),'Courses')]/parent::*")
    #find the first child element of the parent
    driver.find_element(By.XPATH,"(//div[@id='solutions']//p[starts-with(text(),'Courses')]/parent::*/child::*)[1]").click()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[starts-with(text(),'Courses')]/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings
    siblings=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[starts-with(text(),'Courses')]/following-sibling::*")
    print("siblings_count:",len(siblings))
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[starts-with(text(),'Courses')]/preceding::*")
    print("preceding_count:",len(preceding))
    time.sleep(5)

def test_dynamic_practice(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[normalize-space()='Practice']/parent::*")
    #find the first child element of the parent
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[normalize-space()='Practice']/parent::*/child::*[1]").click()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[normalize-space()='Practice']/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings
    siblings=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[normalize-space()='Practice']/following-sibling::*")
    print("siblings_count:",len(siblings))
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[normalize-space()='Practice']/preceding::*")
    print("preceding_count:",len(preceding))
    time.sleep(5)

def test_dynamic_resources(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/parent::*")
    #find the first child element of the parent
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/parent::*/child::*[1]").click()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings
    siblings=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/following-sibling::*")
    print("siblings_count:",len(siblings))
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/preceding::*")
    print("preceding_count:",len(preceding))
    time.sleep(5)

def test_dynamic_ourproducts(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[contains(text(),'Our Products')]/parent::*")
    #find the first child element of the parent
    driver.find_element(By.XPATH,"//div[@id='solutions']//p[contains(text(),'Our Products')]/parent::*/child::*[1]").click()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[contains(text(),'Our Products')]/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings
    siblings=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[contains(text(),'Our Products')]/following-sibling::*")
    print("siblings_count:",len(siblings))
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"//div[@id='solutions']//p[contains(text(),'Our Products')]/preceding::*")
    print("preceding_count:",len(preceding))
    time.sleep(5)

def test_dynamic_login(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"(//button[normalize-space()='Login'])[1]/parent::*")
    #find the first child element of the parent
    driver.find_element(By.XPATH,"(//button[normalize-space()='Login'])[1]/parent::*/child::*[1]").click()
    time.sleep(5)
    driver.back()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"(//button[normalize-space()='Login'])[1]/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings
    siblings=driver.find_elements(By.XPATH,"(//button[normalize-space()='Login'])[1]/following-sibling::*")
    print("siblings_count:",len(siblings))
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"(//button[normalize-space()='Login'])[1]/preceding::*")
    print("preceding_count:",len(preceding))
    time.sleep(5)

def test_dynamic_signup(setup):
    driver = setup
    #find the parent element
    driver.find_element(By.XPATH,"(//button[text()='Sign up'])[1]/parent::*")
    #find the first child element of the parent-here the first child is login button
    driver.find_element(By.XPATH,"(//button[text()='Sign up'])[1]/parent::*/child::*[1]").click()
    time.sleep(5)
    driver.back()
    #locate  the second sibling-No 2nd sibling only one sibling is there
    #Select parent of element with href
    driver.find_element(By.XPATH,"//a[@href='#welcome']/parent::*")
    #Find all ancestoral elements
    ancestors=driver.find_elements(By.XPATH,"(//button[text()='Sign up'])[1]/ancestor::*")
    print("ancestors_count:",len(ancestors))
    #Locate all following siblings-no following sibling
    #Select all preceding elements
    preceding=driver.find_elements(By.XPATH,"(//button[text()='Sign up'])[1]/preceding::*")
    print("preceding_count:",len(preceding))
    time.sleep(5)