import requests
from  bs4 import BeautifulSoup as soup
from urllib.parse import urljoin
from urllib.parse import urlparse, urlunparse
base = "https://audiopub.site"
base_url = "https://audiopub.site/?sort=createdAt&order=DESC&page="
def get_url(page):
    url = base_url+str(page)
    return url
def get_audio_links(page):
    url = get_url(page)
    response = requests.get(url,timeout = 5)
    response.raise_for_status()
    parser = soup(response.content,"html.parser")
    links = parser.find_all("a")
    good_links = []
    for link in links:
        link = link.get("href")
        if(link is None):
            continue
        if("listen"  in link):
            good_links.append(urljoin(base,link))
    return good_links
def convert_to_download(link):
    parts = urlparse(link)
    if("listen" not in parts.path):
        return None
    path = parts.path.replace("/listen","/audio",1)
    return urlunparse(parts._replace(path = path))
def convert_to_audio(link):
    parts = urlparse(link)
    if("audio" not in parts.path):
        return None
    path = parts.path.replace("/audio","/listen",1)
    return urlunparse(parts._replace(path = path))
def get_download_links(page):
    links = get_audio_links(page)
    download_links = []
    for link in links:
        download_links.append(convert_to_download(link))
    return download_links
def get_title(link):
    new_link = convert_to_audio(link)
    response = requests.get(new_link,timeout = 5)
    response.raise_for_status()
    parser = soup(response.text,"html.parser")
    title = parser.find("h1")
    if(title is None):
        return None
    return title.text
def is_valid(link):
    if base in link and "listen" in link or base in link and "download" in link:
        return True
    return False