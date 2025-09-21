import requests
import csv
from bs4 import BeautifulSoup as bs

url = "https://www.eduroam.jp/participants/siteinfo.html"

response = requests.get(url)
results = []

if response.status_code == 200:
    print(f"Status code: {response.status_code}\nSuccessfully retrieved the webpage.")

    soup = bs(response.text, 'html.parser')
    rows = soup.find_all('tr')

    for row in rows:
        row = bs(str(row), 'html.parser')
        dataset = row.find_all('td', limit=2)
        
        result = {}

        name = bs(str(dataset[0]), 'html.parser')
        name.br.replace_with(" ")
        result["name"] = name.get_text().replace("\n", "")

        location = bs(str(dataset[1]), 'html.parser')
        location.br.replace_with(" ")
        result["location"] = location.get_text()

        results.append(result)

else:
    print(f"Status code: {response.status_code}\nFailed to retrieve the webpage.")


results = results[1:]
print(results)
print(f"Number of institutions: {len(results)}")
