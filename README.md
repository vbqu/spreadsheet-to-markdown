# Spreadsheet to Markdown · GridQuill

**From spreadsheet to README.** Paste tab-separated cells and get a Markdown table with aligned columns.

[Download ZIP](https://github.com/vbqu/spreadsheet-to-markdown/archive/refs/heads/main.zip) · [MIT](LICENSE) · Built by [vbqu](https://github.com/vbqu)

![GridQuill in a Chromium browser](preview.png)

## Quick start

Extract the ZIP and open **index.html** in a modern browser. All processing happens locally. The app has no external dependencies and makes no network requests. Reloading resets the workspace.

Copy cells from your spreadsheet or choose comma or semicolon input. Quoted cells can include line breaks and escaped double quotes. Short rows get padded. Choose the alignment of each column independently.

The tool trims cell edges, escapes pipes and converts embedded newlines to HTML line breaks. Inline Markdown such as links remains active, so review untrusted input. Limits are 200,000 UTF-16 code units, 50 columns and 25,000 input cells.

## Optional Windows setup

Run **Install.cmd** from the extracted folder to install for the current user. Setup copies the page into `%LOCALAPPDATA%\Programs\GridQuill` and adds a Start menu launcher. To uninstall, delete that folder and `%APPDATA%\Microsoft\Windows\Start Menu\Programs\GridQuill.cmd`.

## Development

Edit **index.html** directly. To run the offline browser tests, use Python 3.10+ and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the preview or `CHROMIUM` to specify a local browser executable.
