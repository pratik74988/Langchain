import os
import requests

def scrape_linkdein (profile_url : str , mock = False):
    if mock:
        profile = "https://gist.githubusercontent.com/emarco177/859ec7d786b45d8e3e3f688c6c9139d8/raw/5eaf8e46dc29a98612c8fe0c774123a7a2ac4575/eden-marco-scrapin.json"
        response = requests.get(profile, timeout = 10)
    else:
        response = requests.get(profile_url, timeout=10)

    data = response.json()
    data = {
        k:v
        for k, v in data.items()
        if v not in ([], "","",None)
        and k not in ["certifications"]
    }
    data["Search Result"] = profile_url
    return data

if __name__ == "__main__":
    profile = "https://gist.githubusercontent.com/emarco177/859ec7d786b45d8e3e3f688c6c9139d8/raw/5eaf8e46dc29a98612c8fe0c774123a7a2ac4575/eden-marco-scrapin.json"
    res = scrape_linkdein(profile, mock = True )
    print(res)