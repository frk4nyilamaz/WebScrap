![WebScrap project cover](assets/project-cover.svg)

# WebScrap

An experimental Python learning project exploring browser automation and Instagram comment collection with Selenium. It is preserved as a portfolio snapshot of an earlier learning exercise.

**Compatibility with the current Instagram interface has not been verified.** The original algorithms, absolute XPath selectors, fixed delays, and script structure are retained. These scripts may require changes before they can run successfully.

## Scripts

| File | Purpose | Output |
| --- | --- | --- |
| `allPosts.py` | Opens a target profile's Reels and attempts to collect comments while moving between videos. | `NEW.txt` |
| `instagramComments.py` | Opens the Reels feed and attempts to collect comment usernames, text, like counts, and replies. | `generalComments2.txt`, `Yanıtlar2.txt` |

Output files are written to the current working directory in UTF-8 and opened in append mode. Repeated runs can add duplicate entries.

## Requirements

- Python 3 with pip, using a version supported by the installed Selenium release.
- Google Chrome.
- Internet access for Instagram and any required driver download.

Install the dependency from the repository directory, preferably in a virtual environment:

```sh
python -m pip install -r requirements.txt
```

Both scripts use `webdriver.Chrome()` with [Selenium Manager](https://www.selenium.dev/documentation/selenium_manager/) for automatic driver management when no driver is supplied. A personal ChromeDriver path is not required.

## Configuration and usage

Before running a script, replace its login placeholders locally:

- `YOUR_INSTAGRAM_USERNAME`
- `YOUR_INSTAGRAM_PASSWORD`

In `allPosts.py`, also replace `YOUR_TARGET_USERNAME` in the target profile URL. The commented examples in `instagramComments.py` use `YOUR_REEL_ID` as a placeholder.

Keep real credentials and collected data out of commits. Generated output files are included in `.gitignore`.

Run one script from the repository directory:

```sh
python allPosts.py
```

or:

```sh
python instagramComments.py
```

## Limitations and validation

- This is an unfinished learning experiment, not a maintained scraper.
- Absolute XPath selectors depend on the Instagram layout used during development.
- Fixed delays and original collection behavior are preserved, including a 21,111-second pause in `allPosts.py` after opening the first video.
- Login prompts, loading behavior, and interface changes may interrupt execution or produce incomplete results.
- Validation for this portfolio cleanup is limited to Python syntax checks and static review. No live Instagram testing was performed.
