
# Topic: Login Automation
from selenium import webdriver
from selenium.webdriver.common.by  import  By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/login")

usernameInput = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.ID, "username"))
)

username.send_keys("Anindya")