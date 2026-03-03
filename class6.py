from selenium import webdriver
import time 


driver = webdriver.Chrome()

driver.get("https://www.bbc.com/news")

# Giving some time to load the page..

time.sleep(3)

# Let it slow down ...
current_position = 0
scroll_step = 200 #Per scroll length
#Run an infintite loop to scroll down the page...

while True: # while 5>2 {hidden meaning}
    current_position = current_position + scroll_step
    driver.execute_script(f"window.scrollTo(0, {current_position})")
    
    #give a little time to observe the webpage
    time.sleep(1)