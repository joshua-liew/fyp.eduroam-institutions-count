import requests
import csv
import time
import os
from dotenv import load_dotenv
from bs4 import BeautifulSoup as bs
#from geopy.geocoders import Nominatim as nm
from geopy.geocoders import GoogleV3

load_dotenv()
#API_KEY = os.getenv('GOOGLE_GEOCODING_API')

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

        location = str(dataset[1])
        location_dict = {}
        location = location.split('<br/>')
        location_dict["en"] = location[0].strip("<td>")
        location_dict["ja"] = location[1].strip("</td>")
        result["location"] = location_dict

        results.append(result)


else:
    print(f"Status code: {response.status_code}\nFailed to retrieve the webpage.")


results = results[1:]
print(f"Number of institutions: {len(results)}")


def in_tohoku(inst):
    tohoku = ["Aomori", "Akita", "Iwate", "Yamagata", "Fukushima", "Miyagi"]
    for pref in tohoku:
        if pref in inst['location']['en']:
            return True
    return False


def in_shutoken(inst):
    shutoken = ["Tokyo", "Saitama", "Chiba", "Kanagawa", "Ibaraki", "Tochigi", "Gunma"]
    for pref in shutoken:
        if pref in inst['location']['en']:
            return True
    return False


def in_tokyo(inst):
    pref = "Tokyo"
    return (pref in inst['location']['en'])


institutions_in_tohoku = list(filter(in_tohoku, results))
print(f"Number of institutions in Tohoku: {len(institutions_in_tohoku)}")

institutions_in_shutoken = list(filter(in_shutoken, results))
print(f"Number of institutions in Shutoken: {len(institutions_in_shutoken)}")

institutions_in_tokyo = list(filter(in_tokyo, results))
print(f"Number of institutions in Tokyo: {len(institutions_in_tokyo)}")
#print(institutions_in_tohoku)

#geolocator = nm(user_agent="fyp", timeout=10)
#geolocator = GoogleV3(api_key=API_KEY)
#for institution in results:
#    name = str(institution['name']['ja'])
#    try:
#        location = geolocator.geocode(name)
#        if not location:
#            print(f"Could not locate institute: {name}")
#    except Exception as e:
#        print(f"Error geocoding {name}: {e}")
#
#    time.sleep(1)
