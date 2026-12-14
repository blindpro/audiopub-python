from audiopub import client
def test_get_page():
    titles = client.get_page(1)
    assert len(titles)>0
def test_invalid_page():
    titles = client.get_page(1000000)
    assert titles == None