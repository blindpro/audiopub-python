# audiopub

A Python package for browsing, searching and downloading audio from [audiopub.site](https://audiopub.site), an open audio sharing platform.

This is an unofficial package. It works by reading the site's web pages, so a change to the site could break it.

## Install

```
pip install audiopub
```

Requires Python 3.10 or newer.

## Quick start

Search for something and download the first result:

```python
from audiopub import client

links = client.search("fortnite")
if links:
    file_name = client.download(links[0])
    print("Saved", file_name)
else:
    print("Nothing found")
```

The file is saved in the folder you run the script from, using the audio's title as the file name. If a file with that name already exists, it is overwritten.

## More examples

### Get the titles on a page

Page 1 has the newest uploads.

```python
titles = client.get_page(1)
if titles:
    for title in titles:
        print(title)
```

### Search for titles instead of links

```python
titles = client.search("fortnite", output_links=False)
```

### Find an audio by its title

The title must match exactly, and only the page you give is checked.

```python
titles = client.get_page(1)
download_link = client.get_link(titles[0], 1)
listen_link = client.get_link(titles[0], 1, download=False)
```

## Functions

These are all in `audiopub.client`:

- `get_page(page)` returns a list of the titles on a page.
- `search(query, output_links=True)` returns a list of links to the matching audios, or a list of titles if `output_links` is `False`.
- `get_link(title, page, download=True)` returns the download link for the audio with that title, or its listen page link if `download` is `False`.
- `download(link)` saves an audio and returns the file name. It accepts a listen link or a download link.

## Good to know

- `get_page`, `search` and `get_link` return `None` when nothing is found.
- `download` returns `False` if the link is not an audiopub.site audio link.
- If the site can't be reached or returns an error, you get an exception from the `requests` library, such as `requests.HTTPError`.
- Getting titles is slower than getting links, because each title needs its own request.

## License

MIT. See the LICENSE file.
