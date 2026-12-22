import requests
import sys
import re
from pathlib import Path
import time
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("url")
parser.add_argument("-f", "--found", action="store_true")
args = parser.parse_args()

url = args.url

try:
    response = requests.get(url)
    if response.status_code == 200:
        print(url + " is correct and reachable URL")
except requests.exceptions.RequestException:
    print("Error: " + url + " is not correct or not reachable URL")
    exit()

fake = requests.get(url + "/zzz-not-real-123", allow_redirects=False)
base_code = fake.status_code
base_len = len(fake.text)

WORDLIST = Path(__file__).parent / "wordlists" / "graphql.txt"
paths = WORDLIST.read_text().split()
for i in paths:
    response = requests.get(url + "/" + i, allow_redirects=False)
    same = (response.status_code == base_code and len(response.text) == base_len)
    if same:
        print(url + "/" + i + " is found ---------------------!!")
    elif not args.found:
        if response.status_code != 200:
            continue
        print(url + "/" + i + " is not found")
        time.sleep(0.5)