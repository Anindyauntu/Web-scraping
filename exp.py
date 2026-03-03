from selenium import webdriver
import time

wdriver = webdriver.Chrome()
wdriver.get("https://share.google/KOePYPNPKz1Pl3F3z")

time.sleep(2)

current_pos = 0
per_scroll = 211

while 5>0:
    current_pos = current_pos + per_scroll
    wdriver.execute_script(f"window.scrollTo(0,{current_pos})")
    
    time.sleep(1)
    
# WEBPAGE SCROLLING AUTOMATICALLY THROUGH THE MODULE OF SELENIUM.


