import requests
import sys
import re
from pathlib import Path
import time
import click


WORDLIST = Path(__file__).parent / "wordlists" / "graphql.txt"
paths = WORDLIST.read_text().split()
WORDLIST = Path(__file__).parent / "wordlists" / "graphql_large.txt"
paths_l = WORDLIST.read_text().split()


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
@click.option('-f', '--find', is_flag=True, help='Only show found directories')
@click.option('-l', '--list', is_flag=True, help='Give you larger wordlist, contain +1000')
def main(url, find, list):
    url = CHECK_URL(url)
    base_code, base_len = FALSE_ALARM(url)

    if list:
        wordlist = paths_l
    else: 
        wordlist = paths

    for i in wordlist:
        endpoint = url + "/" + i
        response = requests.get(endpoint, allow_redirects=False)
        false = (response.status_code == base_code and len(response.text) == base_len)
        if false or response.status_code == 404:    #fix it, could be not 200
            if not find:
                print(endpoint + "         [[ is not found")

        else:
            print(endpoint + " is found  !!-------------------------!!")
            r = requests.post(endpoint, json={"query":"{__typename}"}, timeout=5)
            print(r.status_code, r.text[:200])   

        time.sleep(0.01)

if __name__== "__main__":
    main()