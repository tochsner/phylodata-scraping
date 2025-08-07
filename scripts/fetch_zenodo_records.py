"""Fetched all Zenodo datasets that match the query 'beast +filetype:xml' and store them into
a json file."""

import requests
import json
import time

ACCESS_TOKEN = "qLIGqwUzBjm52TLjhPR2H1vz1XRYtDZpVjnUhZCRf1Pi3vvTiluC9T8IiRYD"

hits = []
page = 1

while True:
    try:
        response = requests.get(
            'https://zenodo.org/api/records',
            params={
                'q': 'beast +filetype:xml',
                'type': 'dataset',
                'access_right': 'open',
                'size': 100,
                'page': page,
                'access_token': ACCESS_TOKEN,
            }
        ).json()
    except:
        time.sleep(5)
        continue

    if "hits" not in response:
        time.sleep(5)
        continue
    
    hits += response["hits"]["hits"]

    print(f"{len(hits)} of {response['hits']['total']} hits found...")

    with open("data/zenodo_hits.json", "w") as handle:
        json.dump(hits, handle)
    
    if "next" in response["links"]:
        page += 1
    else:
        break
