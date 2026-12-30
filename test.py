"""Offline integration checks for GridQuill by vbqu."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    p = browser.new_page(offline=True, timezone_id="Europe/Prague",
                         viewport={"width": 1180, "height": 830})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.set_default_timeout(4000)
    p.goto(Path(__file__).resolve().with_name("index.html").as_uri())
    assert not errors, errors
    if os.getenv("SCREENSHOT"):
        p.screenshot(path="preview.png", full_page=True)
    p.set_viewport_size({"width": 360, "height": 800})
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    def out():
        return p.input_value("#out")

    assert r'CSV \| JSON' in out()
    p.select_option('#sep',label='Commas')
    p.fill('#src','A,B\n"hello, there","line\nbreak"\n3')
    assert 'hello, there | line<br>break' in out()
    assert '| 3 |  |' in out()
    p.select_option('#align select:first-child',index=2)
    assert '---:' in out()
    p.fill('#src','"bad')
    assert not out()
    p.fill('#src','X,Y\n"one ""two""",é')
    assert 'one "two"' in out()

    with p.expect_download() as save:
        p.click('#save')
    assert save.value.path().read_text(encoding="utf-8")==out()

    assert not errors, errors
    browser.close()
    print("GridQuill passed")
