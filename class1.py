
# Web Scraping - an auntomated way of collecting data from website and converting it into HTML...


#Write a code to open any website ...

import webbrowser 

url = str(input("Enter the web link:"))
print("The website is opening ...")
webbrowser.open(url)

print("Request Successful !")