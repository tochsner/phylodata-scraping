import requests
import phylodata
from io import BytesIO
from phylodata.process.files.parse_files import parse_beast2_config, parse_beast2_trees
from phylodata.errors import ValidationError
from tqdm import tqdm
from time import sleep
import json
from pfilter import pfilter

with open("data/zenodo_hits.json") as handle:
    hits = json.load(handle)

TREE_EXTENSIONS = {
    "trees", "nex", "tre", "tree", "nxs"
}

def get_extension(file):
    return file["key"].split(".")[-1]

def has_trees_file(hit):
    return bool(TREE_EXTENSIONS & {get_extension(file) for file in hit["files"]})

def is_beast2_xml(file):
    link = file["links"]["self"]

    content = requests.get(link)
    bytes_io = BytesIO(content.content)
    bytes_io.name = "" # we need this as phylodata expects the BytesIO object to have a name attribute

    if content.status_code == 429:
        # we are rate limited
        # wait and try again
        sleep(5)
        return is_beast2_xml(file)
    
    try:
        next(parse_beast2_config(bytes_io))
        return True
    except ValidationError as e:
        # we failed to parse the XML file
        return False

def has_beast2_xml(hit):
    has_beast2_xml = False
    
    for file in hit["files"]:
        if get_extension(file) == "xml" and is_beast2_xml(file):
            file["is_beast2_xml"] = True
            has_beast2_xml = True
        else:
            file["is_beast2_xml"] = False

    return has_beast2_xml

filtered_hits = list(filter(has_trees_file, hits))
filtered_hits = pfilter(has_beast2_xml, filtered_hits)

with open("data/filtered_zenodo_hits.json", "w") as handle:
    json.dump(filtered_hits, handle)