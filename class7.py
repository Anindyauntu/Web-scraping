from selenium import webdriver
import time

driver = webdriver.Edge()
driver.get("https://share.google/CQNt6L4XL6I6iNlSK")
time.sleep(2)

current_p = 0
scroll_step = 250

while True :
    current_p = current_p + scroll_step
    driver.execute_script(f"window.scrollTo(0,{current_p})")
    
    time.sleep(0.2)  
    
    webpage_height = driver.execute_script("return document.body.scrollHeight")
    
    if current_p >= webpage_height :
        break
    
    
# shutting the browser off.
driver.quit()
