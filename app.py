class app:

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
WORDLIST = Path(__file__).parent / "wordlists" / "graphql.txt"
paths = WORDLIST.read_text().split()

def CHECK_URL():
    url = args.url
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print(url + " is correct and reachable URL")
    except requests.exceptions.RequestException:
        print("Error: " + url + " is not correct or not reachable URL")
        exit()


''' Some websites return 200 for every path. So I request a page that can't exist
 (/zzz...) and save its response as a reference. If another path gives the same response
  as the reference, it isn't available, even if the code is 200. '''

def FALSE_ALARM(code, len):
    fake = requests.get(url + "/zzz-not-real-123", allow_redirects=False)
    base_code = fake.status_code
    base_len = len(fake.text)


def main():
    CHECK_URL()
    for i in paths:
        response = requests.get(url + "/" + i, allow_redirects=False)
        same = (response.status_code == FALSE_ALARM(base_code,) and len(response.text) == FALSE_ALARM(,base_len))
        if same:
            print(url + "/" + i + " is found ---------------------!!")
        elif not args.found:
            if response.status_code != 200:
                continue
            print(url + "/" + i + " is not found")
            time.sleep(0.5)