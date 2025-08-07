import requests
import json

ACCESS_TOKEN = "qLIGqwUzBjm52TLjhPR2H1vz1XRYtDZpVjnUhZCRf1Pi3vvTiluC9T8IiRYD"

hits = []
page = 1

while True:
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

    hits += response["hits"]["hits"]

    print(f"{len(hits)} of {response['hits']['total']} hits found...")
    
    if "next" in response["links"]:
        page += 1
    else:
        break

with open("data/zenodo_hits.json", "w") as handle:
    json.dump(hits, handle)
