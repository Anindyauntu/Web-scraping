from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://quotes.toscrape.com/")

time.sleep(10)
driver.quit()