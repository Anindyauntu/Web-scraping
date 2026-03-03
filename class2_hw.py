
# Topic: Scrap data from a static website
# packages needed: 
# 1. requests - to request data from the website
# 2. BeautifulSoup - to beautify the data
# Installation process:
# pip install requests
# pip install beautifulsoup4

import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

quotes = soup.find_all("span", class_="text")
for q in quotes[:5]:
    print(q.text)


