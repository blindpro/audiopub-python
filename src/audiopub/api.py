import re
import requests
from  bs4 import BeautifulSoup as soup
from urllib.parse import urljoin
from urllib.parse import urlparse, urlunparse,quote
base = "https://audiopub.site"
base_url = "https://audiopub.site/?sort=createdAt&order=DESC&page="
search_url = "https://audiopub.site/search?q="
def get_url(page):
    url = base_url+str(page)
    return url
def page_valid(page):
    if page<1 or page>=1000000:
        return False
    return True
def get_audio_links(page):
    if isinstance(page,int):
        if not page_valid(page):
            return None
        url = get_url(page)
    elif isinstance(page,str):
        url = page
    else:
        return None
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
    if len(good_links) == 0:
        return None
    return good_links
def convert_to_download(link):
    if not is_valid(link):
        return None
    parts = urlparse(link)
    if("listen" not in parts.path and "audio" in parts.path):
        return link
    path = parts.path.replace("/listen","/audio",1)
    return urlunparse(parts._replace(path = path))
def convert_to_audio(link):
    if not is_valid(link):
        return None
    parts = urlparse(link)
    if "listen" in parts.path:
        return link
    path = parts.path.replace("/audio","/listen",1)
    return urlunparse(parts._replace(path = path))
def get_download_links(page):
    if not page_valid(page):
        return None
    links = get_audio_links(page)
    if links is None:
        return None
    download_links = []
    for link in links:
        download_links.append(convert_to_download(link))
    if len(download_links) == 0:
        return None
    return download_links
def get_title(link):
    new_link = convert_to_audio(link)
    response = requests.get(new_link,timeout = 5)
    response.raise_for_status()
    parser = soup(response.content,"html.parser")
    title = parser.find("h1")
    if(title is None):
        return None
    return title.text.strip()

def get_page_titles(page):
    if not page_valid(page):
        return None
    url = get_url(page)
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    parser = soup(response.content, "html.parser")
    heading = parser.find("h2",string="Audio list sorted by date descending")
    if heading is None:
        return None
    titles = []
    for article in heading.find_all_next("article", class_="audio-item"):
        link = article.find("a", href=True)
        if link is None:
            continue
        text = link.get_text(strip=True)
        if not text:
            continue
        titles.append(text)
    return titles if titles else None
def is_valid(link):
    parsed = urlparse(link)
    if parsed.hostname == "audiopub.site" and parsed.path.startswith("/listen") or parsed.hostname == "audiopub.site" and parsed.path.startswith("/audio"):
        return True
    return False
def clean_filename(name):
    return re.sub(r'[<>:"/\\|?*]', "_", name)
def build_search_url(query):
    return quote(search_url+query,safe=":/?=&")
def search(query):
    url = build_search_url(query)
    links = get_audio_links(url)
    if links is None:
        return None
    return links