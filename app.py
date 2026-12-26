import requests
import sys
import re
from pathlib import Path
import time
import click


WORDLIST = Path(__file__).parent / "wordlists" / "graphql.txt"
paths = WORDLIST.read_text().split()


def CHECK_URL(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print(url + " is correct and reachable URL")
            return url
        else:
            print(url + "Your URL is not give 200 OK")
    except requests.exceptions.RequestException:
        print("Error: " + url + " is not correct or not reachable URL")
        exit()



''' Some websites return 200 for every path. So I request a page that can't exist
 (/zzz...) and save its response as a reference. If another path gives the same response
  as the reference, it isn't available, even if the code is 200. '''

def FALSE_ALARM(url):
    fake = requests.get(url + "/zzz-not-real-123", allow_redirects=False)
    base_code = fake.status_code
    base_len = len(fake.text)
    return base_code,base_len

@click.command()
@click.option('-u', '--url', prompt='The URL', help='The URL you want use it')
@click.option('-f', '--fnd', is_flag=True, help='Only show found directories')
def main(url, fnd):
    url = CHECK_URL(url)
    base_code, base_len = FALSE_ALARM(url)

    for i in paths:
        response = requests.get(url + "/" + i, allow_redirects=False)
        false = (response.status_code == base_code and len(response.text) == base_len)
        if false or response.status_code != 200:
            if not fnd:
                print(url + "/" + i + " is not found")
        else:
            print(url + "/" + i + " is found  ---------------------!!")
        time.sleep(0.5)

if __name__== "__main__":
    main()