import requests
import csv
from bs4 import BeautifulSoup as bs

url = "https://www.eduroam.jp/participants/siteinfo.html"

response = requests.get(url)
if response.status_code == 200:
    soup = bs(response.text, 'html.parser')
    print(soup.prettify())

    print(f"Status code: {response.status_code}\nSuccessfully retrieved the webpage.")
else:
    print(f"Status code: {response.status_code}\nFailed to retrieve the webpage.")
