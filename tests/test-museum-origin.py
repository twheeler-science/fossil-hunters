"""Ensure visitors can skip, open and collapse the name plaque."""
from pathlib import Path
import os, sys
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'], args=['--no-sandbox'])
    for width, touch in [(1366, False), (390, True)]:
        page = browser.new_page(viewport={'width': width, 'height': 844}, has_touch=touch)
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        page.get_by_role('button', name='Enter Fossil Museum').click()
        plaque = page.locator('#museumOrigin')
        key = plaque.locator('summary')
        verify = plaque.get_by_text('The real story: Nicolaus Steno')
        expect(verify).to_be_hidden()
        if touch:
            key.tap()
        else:
            key.focus()
            key.press('Enter')
        expect(verify).to_be_visible()
        expect(plaque.get_by_text('Our story in Fossil Hunters. (Fiction)')).to_be_visible()
        expect(plaque.get_by_role('link')).to_have_attribute('href', 'https://science.nasa.gov/earth/earth-observatory/nicolaus-steno/')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 2')
        key.click()
        expect(verify).to_be_hidden()
        page.get_by_role('button', name='Back to base').click()
        expect(page.locator('#world')).to_be_visible()
        assert not errors, errors
        page.close()
print('PASS: plaque closed by default, keyboard and touch expansion, collapse, source link, mobile layout, return to mine.')
