import requests
import csv
from bs4 import BeautifulSoup as bs
from geopy.geocoders import Nominatim as nm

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
        names = name.find_all('a')
        name_dict = {}
        for i in range(len(names)):
            n = bs(str(names[i]), 'html.parser')
            if i == 0:
                name_dict["en"] = n.get_text().strip("\n")
            else:
                name_dict["ja"] = n.get_text().strip("\n")
        result["name"] = name_dict

        location = bs(str(dataset[1]), 'html.parser')
        location.br.replace_with(" ")
        result["location"] = location.get_text()

        results.append(result)

else:
    print(f"Status code: {response.status_code}\nFailed to retrieve the webpage.")


results = results[1:]
print(f"Number of institutions: {len(results)}")
print(results)
#
#geolocator = nm(user_agent="fyp")
#name = results[0]['name']
#print(name)
#location = geolocator.geocode("Hokkaido University 国立大学法人北海道大学")
#if location:
#    print(location)
#else:
#    print("Could not locate institution")
