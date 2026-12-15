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
            if download == True:
                return api.convert_to_download(link)
            else:
                return link
    return None
def download(link):
    if not api.is_valid(link):
        return False
    title = api.get_title(link)
    link = api.convert_to_download(link)
    response = requests.get(link,stream = True,timeout = 30)
    response.raise_for_status()
    file_name = api.clean_filename(title)+".ogg"
    try:
        with open(file_name,"wb") as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
    finally:
        response.close()
    return file_name
def search(query,output_links = True):
    links = api.search(query)
    if links is None:
        return None
    if output_links:
        return links
    else:
        titles = []
        for link in links:
            titles.append(api.get_title(link))
        return titles