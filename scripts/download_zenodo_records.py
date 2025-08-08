import json
from tqdm import tqdm
from pathlib import Path
import shutil
import requests
from time import sleep

with open("data/filtered_zenodo_hits.json") as handle:
    hits = json.load(handle)

RELEVANT_EXTENSIONS = {
    "zip", "gzip", "tar", "xml", "trees", "nex", "tre", "tree", "nxs", "log", "fasta", "fa", "fas"
}
OUTPUT_DIR = Path("/cluster/scratch/ochsneto/phylodata_scraped_data") / "zenodo"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def get_extension(file):
    return file["key"].split(".")[-1]


def download_hit(hit):
    directory = OUTPUT_DIR / str(hit["id"])
    directory.mkdir(parents=True, exist_ok=True)

    with open(directory / "zenodo_metadata.json", mode="w") as file:
        json.dump(hit, file)
    
    for file in hit["files"]:
        if get_extension(file) not in RELEVANT_EXTENSIONS:
            continue
        
        path = directory / file["key"]

        if path.exists():
            continue
        
        url = file["links"]["self"]
        response = requests.get(url, stream=True)

        while response.status_code == 429:
            # we are rate limited
            # wait and try again
            print("Timeout, we wait.")
            sleep(5)
            response = requests.get(url, stream=True)

        with open(path, mode="wb") as file:
            for chunk in response.iter_content(chunk_size=8 * 1024):
                file.write(chunk)

for hit in tqdm(hits):
    download_hit(hit)
