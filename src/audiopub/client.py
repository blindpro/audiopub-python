import requests
from . import  api
def get_page(page):
    titles = []
    links = api.get_audio_links(page)
    if links is None:
        return None
    for link in links:
        titles.append(api.get_title(link))
    return titles
def get_link(title,page,download = True):
    links = api.get_audio_links(page)
    if links is None:
        return None
    for link in links:
        if api.get_title(link) == title:
            if download == true:
                return api.convert_to_download(link)
            else:
                return link
    return None
def download(link):
    if not api.is_valid(link):
        return False
    title = api.get_title(link)
    response = requests.get(link,stream = True,timeout = 5)
    response.raise_for_status()
    with open(title+".ogg","wb") as file:
        for chunk in response.iter_content(chunk_size=8192):
            file.write(chunk)
