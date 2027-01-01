import requests
import sys
import re
from pathlib import Path
import time
import click
import subprocess


WORDLIST = Path(__file__).parent / "wordlists" / "graphql.txt"
paths = WORDLIST.read_text().split()
WORDLIST = Path(__file__).parent / "wordlists" / "graphql_large.txt"
paths_l = WORDLIST.read_text().split()

BANNER = r"""
                                                                  ':oko'
                                                             .,cdOko,
           .           reachable URL                     .;lx00d:.
          .k                                       .';cx0Kxl;.
    .....':k.                         ....',:cloxO00xo:,.
 c0NMMMMWNXXXKOkxxkOkkxdxxdxxxkkxkkO0XXK0Okkdoc;,..
,MW'.....'dO.......'''.'''''''''.......
 ;'       :o
          .
"""



def CHECK_URL(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print(url + " is correct and reachable URL")
            print(BANNER)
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
    

def GET_ENGINE(endpoint):    
    try:
        r = requests.post(endpoint, json={"query": "query { __schema { __typename } }"}, timeout=5)
    except requests.exceptions.RequestException:
        return None, None

    text = r.text.lower()
    if "hasura" in text:
        return "Hasura", None       # currently None is instead of Version number
    if "apollo" in text or ("extensions" in text and "code" in text):
        return "Apollo", None
    if "graphene" in text:
        return "Graphene", None
    return "Unknown", None



def search_searchsploit(engine, version):
    query = engine if not version else f"{engine} {version}"
    result = subprocess.run(["searchsploit", query], capture_output=True, text=True)
    print(result.stdout)



@click.command()
@click.option('-u', '--url', prompt='The URL', help='The URL you want use it')
@click.option('-f', '--find', is_flag=True, help='Only show found directories')
@click.option('-l', '--list', is_flag=True, help='Give you larger wordlist, contain +1000')
@click.option('-w', '--wordlist', type=click.Path(exists=True), help='Path to your own wordlist file')
def main(url, find, list, wordlist):
    url = CHECK_URL(url)
    base_code, base_len = FALSE_ALARM(url)

    if wordlist:
        wordlist_paths = Path(wordlist).read_text().split()
    elif list:
        wordlist_paths = paths_l
    else:
        wordlist_paths = paths

    for i in wordlist_paths:
        endpoint = url + "/" + i
        response = requests.get(endpoint, allow_redirects=False)
        false = (response.status_code == base_code and len(response.text) == base_len)
        if false or response.status_code == 404:
            if not find:
                print(endpoint + "         [[ is not found")

        else:
            print(endpoint + " is found  !!-------------------------!!")
            engine, version = GET_ENGINE(endpoint)
            print(f"Engine: {engine}, Version: {version}")
            if engine != "Unknown":
                search_searchsploit(engine, version)

        time.sleep(0.01)


if __name__== "__main__":
    main()
