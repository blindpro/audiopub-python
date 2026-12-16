from audiopub import client
from audiopub import api
titles = api.get_page_titles(1)
print(titles[0])
print(client.get_link(titles[0],1))