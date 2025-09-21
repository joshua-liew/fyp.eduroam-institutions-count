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


def in_hokkaido(inst):
    prefectures = ["Hokkaido"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_tohoku(inst):
    prefectures = ["Aomori", "Akita", "Iwate", "Yamagata",
                   "Fukushima", "Miyagi", "Sendai"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_north_kanto(inst):
    prefectures = ["Ibaraki", "Tochigi", "Gunma", "Yamanashi", "Nagano",]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_south_kanto(inst):
    prefectures = ["Saitama", "Chiba", "Tokyo", "Kanagawa",]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_toukai(inst):
    prefectures = ["Shizuoka", "Gifu", "Aichi", "Mie", "Nagoya"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_hokuriku(inst):
    prefectures = ["Niigata", "Toyama", "Ishikawa", "Fukui"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_kinki(inst):
    prefectures = ["Shiga", "Kyoto", "Nara", "Wakayama", "Osaka", "Hyogo"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_chukoku(inst):
    prefectures = ["Tottori", "Shimane", "Okayama", "Hiroshima", "Yamaguchi"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_shikoku(inst):
    prefectures = ["Tokushima", "Kagawa", "Ehime", "Kochi"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_kyushu(inst):
    prefectures = ["Fukuoka", "Saga", "Nagasaki", "Oita",
                   "Kumamoto", "Miyazaki", "Kagoshima"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_okinawa(inst):
    prefectures = ["Okinawa"]
    for pref in prefectures:
        if pref in inst['location']['en']:
            return True
    return False


def in_tokyo(inst):
    pref = "Tokyo"
    return (pref in inst['location']['en'])


functions = [in_hokkaido, in_tohoku, in_north_kanto, in_south_kanto,
             in_toukai, in_hokuriku, in_kinki, in_chukoku, in_shikoku,
             in_kyushu, in_okinawa]
for func in functions:
    institutions = list(filter(func, results))
    print(f"Number of institutions {func.__name__}: {len(institutions)}")


institutions = list(filter(in_tokyo, results))
print(f"Number of institutions in Tokyo: {len(institutions)}")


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
