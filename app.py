import requests
from tqdm import tqdm

DOMAIN = "jamesg.blog"
WIKI_API = "https://indieweb.org/wiki/api.php"
url = f"{WIKI_API}?action=query&list=exturlusage&euquery={DOMAIN}&format=json&eulimit=500"

response = requests.get(url)
data = response.json()
links = set()
broken_links = set()

for item in data["query"]["exturlusage"]:
    links.add(item["url"])

for link in tqdm(links):
    if link in broken_links:
        continue
    try:
        status_code = requests.head(link).status_code
    except:
        broken_links.add(link)
        continue

    if status_code == 404:
        broken_links.add(link)

with open("broken_links.txt", "w") as f:
    for link in broken_links:
        f.write(link + "\n")
