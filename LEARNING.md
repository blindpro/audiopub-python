# LEARNING

How this file is used: the agent reads it at the start of a session and updates it after each
review. It holds the findings on the code as it stands, the questions the agent will ask me, and
what I have met so far. Keep it short. Status words: **met**, **practised**, **alone**.

## Review of the API

Code as committed in `afac7e0`, unchanged since. Worst first. Each item is the symptom, then the
cheapest way to see it.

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
   type hints, and `api.py` is one flat file with no public surface in `__init__.py`.

9. **A guard that is always true.** `if "audio" not in link` in `convert_to_audio` never rejects
   a site link, because every audiopub URL contains `audiopub`, which contains `audio`.
   Proved: `convert_to_audio("https://audiopub.site/listen/abc")` returns the same listen link
   instead of `None`. So the guard protects nothing, and `get_title` works on a listen link by
   accident.
10. **`get_title` keeps the layout whitespace.** Proved: it returned `'Human Slop  '` for the
    first track on page 1, with two trailing spaces. Callers get a title they cannot compare or
    sort without cleaning it themselves.

## Review of the tests

`tests/test_api.py`, the first version. Worst first.

1. **The pure test makes live calls.** `test_audio_to_download` calls `get_audio_links(1)` only
   to get an input string, then tests `convert_to_download`, which touches no network. The test
   fails when the site is down or slow, for a function that cannot fail that way. Pass a
   literal URL instead.
2. **`links[1]` ties the test to the page order.** The second link changes whenever someone
   uploads. Fewer than two links raises `IndexError`, which reads as a parser bug.
3. **`assert len(links) > 0` passes for garbage.** It says the page had an `a` tag, nothing
   more. A parser that returns thirty navigation links passes this test.
4. **`assert parsed.scheme in parsed` is unreadable.** `parsed` is a tuple of six fields, so
   `in` asks whether the scheme is one of the six. It passes, and nobody knows why. Use
   `assert download_link.startswith("https://audiopub.site/audio/")`.
5. **Four functions are untested:** `convert_to_audio`, `get_title`, `get_download_links`,
   `get_url`. The `None` path is untested too.
6. **No split between live and offline tests.** Mark the network tests `live`, deselect them by
   default, and test the parsers against a saved HTML file.

## Polish order

1. Timeout and status check on both requests. Decide whether to raise `requests` errors or wrap
   them in one error of your own.
2. Replace the substring guards with a path check: `urlparse(link).path.startswith("/listen/")`.
3. Replace `str.replace` on the whole path with a change to the first segment only.
4. Split the tests: pure functions get literal inputs, network tests get a `live` mark.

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
- `convert_to_audio` rejects a link that does not contain `audio`. Which site link fails that
  test, and why does the answer make the guard useless?
- If `get_audio_links` returned thirty navigation links and no audio pages, which assertion in
  the test file would catch it?
- Which of the two tests would still pass if `get_download_links` ignored its argument and
  returned a hardcoded list?

## Open questions

- How does audiopub send an upload? The SvelteKit server source (`the-byte-bender/audiopub-sv`)
  is the only documentation.
- Does anything need a login? If yes, `requests.Session` from day one.
- What is the public surface: functions, or a `Client` class holding a session and a base URL?
- The package is `audiopub` now and `README.md` still says `audiopub-client`. Which name for
  PyPI, and is it free?
- Which parser: `html.parser` is built in, `lxml` is faster and is one more dependency.

## What still needs work

| Concept | Where it lives | Status | Note |
|---|---|---|---|
| HTTP failure modes | `api.py` | met | Timeout, status, and redirects are not handled |
| URL handling | `api.py` | met | `urlparse` and `urlunparse` are still fuzzy |
| Test design | `tests/test_api.py` | met | Live versus offline, and what an assertion proves |
| Python packaging (PEP 621) | `pyproject.toml` | met | Which field does what |
| src layout | `src/audiopub/` | met | Keeps the checkout out of test imports |

## Concepts met

- **2026-12-12 — pyproject.toml (PEP 621)** (met)
  One file that holds the name, version, dependencies and build tool, so every tool reads one place.
  Where it lives: `pyproject.toml`

- **2026-12-12 — src layout** (met)
  The importable package sits inside `src/`, so a test cannot import the working folder by
  accident and pass while the installed package is broken.
  Where it lives: `src/audiopub/`

## Things that broke, or nearly did

- **2026-12-12 — `project.toml` vs `pyproject.toml`**
  The name I used first was not the Python one. Rust uses `Cargo.toml`, Node uses `package.json`.

- **2026-12-12 — `.gitignore` hid this file**
  The entry `learning.md` matched `LEARNING.md`, so the log could never be committed. Removed.

- **2026-12-12 — a check that is always true**
  `if "audio" not in link` looked like a guard. It can never be false for an audiopub URL,
  because `audiopub` contains `audio`. A check that always passes is worse than no check: it
  reads as protection.

## Beliefs I had wrong

- 

## Mastered

- 
