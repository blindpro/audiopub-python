# LEARNING

How this file is used: the agent reads it at the start of a session and updates it after each
review. It holds the findings on the code as it stands, the questions the agent will ask me, and
what I have met so far. Keep it short. Status words: **met**, **practised**, **alone**.

## Review of the first commit

Worst first. Each item is the symptom, then the cheapest way to see it.

1. **No timeout on any request.** `api.py`, the `requests.get` calls in `get_audio_links` and
   `get_title`. A server that accepts the connection and never answers blocks the caller
   forever, with no error and no way out. Check: point `base` at an address that drops packets
   and watch the call never return.
2. **No status check.** `requests.get` does not raise on a 404 or a 500. The error page is
   parsed, no `a` tag matches, and the function returns an empty list. A dead endpoint and an
   empty site look the same. Check: request a path that does not exist and count the results.
3. **Link filtering by substring.** `if "listen" in link` matches any link that contains the
   word anywhere, including a comment permalink or a query string. The filter should test the
   path prefix, not the whole URL.
4. **`str.replace` on the path rewrites every match.** `convert_to_download` turns
   `/listen/listen-again/abc` into `/audio/audio-again/abc`, and `convert_to_audio` does the
   same in reverse. Only the first segment should change.
5. **The two `convert_` functions have opposite contracts.** `convert_to_download` takes a
   listen link and returns an audio link. `convert_to_audio` takes an audio link and returns a
   listen link. The names do not say this, and each returns `None` for a link it does not like.
6. **`None` is passed straight into `requests`.** `get_title(None)` raises
   `TypeError: argument of type 'NoneType' is not iterable`, not a clear error about a bad link.
7. **No `Session`.** Every call opens a new connection. Login cookies cannot be kept, so a
   logged-in call is impossible later without changing the shape of the code.
8. **Small ones.** `os` and `re` are imported and unused. `soup` is used as the name of the
   parser class, which reads like the parsed object. Two copies of the site URL, `base` and
   `base_url`, which will drift. `title.text` keeps whitespace and newlines. No docstrings, no
   type hints, no tests, and `api.py` is one flat file with no public surface in `__init__.py`.

## Questions I will be asked

Each has a wrong answer available. The answers are in the code, not in my memory.

- `get_audio_links` and `get_title` both call `requests.get`. What happens if the server is up
  but never replies, and which line decides how long I wait?
- The site answers a missing page with HTML and status 404. What does `get_audio_links` return
  for that page, and why does that make a broken endpoint hard to notice?
- Which link on the site contains the word "listen" but is not an audio page?
- What is `convert_to_audio("https://audiopub.site/listen/abc")`, and why is that the same input
  `convert_to_download` accepts?
- Where does the second copy of the base URL live, and what breaks when only one copy changes?

## Open questions

- How does audiopub send an upload? The SvelteKit server source (`the-byte-bender/audiopub-sv`)
  is the only documentation.
- Does anything need a login? If yes, `requests.Session` from day one.
- What is the public surface: functions, or a `Client` class holding a session and a base URL?
- Which parser: `html.parser` is built in, `lxml` is faster and is one more dependency.

## What still needs work

| Concept | Where it lives | Status | Note |
|---|---|---|---|
| HTTP failure modes | `api.py` | met | Timeout, status, and redirects are not handled |
| URL handling | `api.py` | met | `urlparse` and `urlunparse` are still fuzzy |
| Python packaging (PEP 621) | `pyproject.toml` | met | Which field does what |
| src layout | `src/audiopub_client/` | met | Keeps the checkout out of test imports |

## Concepts met

- **2026-12-12 — pyproject.toml (PEP 621)** (met)
  One file that holds the name, version, dependencies and build tool, so every tool reads one place.
  Where it lives: `pyproject.toml`

- **2026-12-12 — src layout** (met)
  The importable package sits inside `src/`, so a test cannot import the working folder by
  accident and pass while the installed package is broken.
  Where it lives: `src/audiopub_client/`

## Things that broke, or nearly did

- **2026-12-12 — `project.toml` vs `pyproject.toml`**
  The name I used first was not the Python one. Rust uses `Cargo.toml`, Node uses `package.json`.

- **2026-12-12 — `.gitignore` hid this file**
  The entry `learning.md` matched `LEARNING.md`, so the log could never be committed. Removed.

## Beliefs I had wrong

- 

## Mastered

- 
