import requests
import csv
from bs4 import BeautifulSoup as bs

url = "https://www.eduroam.jp/participants/siteinfo.html"

response = requests.get(url)
if response.status_code == 200:
    print(f"Status code: {response.status_code}\nSuccessfully retrieved the webpage.")

    soup = bs(response.text, 'html.parser')
    rows = soup.find_all('tr')

    for row in rows:
        row = bs(str(row), 'html.parser')
        dataset = row.find_all('td', limit=2)
        
        for data in dataset:
            data = bs(str(data), 'html.parser')
            data.br.replace_with(" ")
            #print(data.get_text())



else:
    print(f"Status code: {response.status_code}\nFailed to retrieve the webpage.")
