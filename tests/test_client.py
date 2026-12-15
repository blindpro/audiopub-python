from pathlib import Path
from urllib.parse import urlparse
from audiopub import client
def test_get_page():
    titles = client.get_page(1)
    assert len(titles)>0
def test_invalid_page():
    titles = client.get_page(1000000)
    assert titles == None
def test_get_link():
    titles = client.get_page(1)
    link = client.get_link(titles[0],1)
    parsed = urlparse(link)
    assert parsed.scheme == "https"
    assert parsed.netloc in parsed
    assert parsed.path.startswith("/audio")
def test_get_invalid_link():
    link = client.get_link("testlbozo69",1)
    assert link is None
def test_download():
    titles = client.get_page(1)
    link = client.get_link(titles[0],1)
    name = client.download(link)
    file_path = Path(name)
    assert file_path.is_file()
    file_path.unlink()
def test_search():
    titles = client.search("fortnite",output_links = False)
    assert len(titles)>0