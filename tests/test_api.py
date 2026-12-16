from urllib.parse import urlparse
from audiopub import api
links = api.get_audio_links(1)
def test_get_audio_links():
    assert len(links) >0
def test_audio_to_download():
    link = links[1]
    download_link = api.convert_to_download(link)
    assert "listen" not in download_link
    parsed = urlparse(download_link)
    assert parsed.scheme in parsed
    assert parsed.netloc in parsed
def test_valid():
    assert api.is_valid("test test test") == False
def test_invalid_page():
    links = api.get_audio_links(8000)
    assert links == None
def test_invalid_download_page():
    links = api.get_download_links(8000)
    assert links == None
def test_search():
    links = api.search("fortnite")
    assert len(links) >0
    link = links[0]
    assert api.is_valid(link)
def test_search_incoding():
    links = api.search("a game")
    assert len(links)>0
def test_get_titles():
    titles = api.get_page_titles(1)
    assert len(titles)>0