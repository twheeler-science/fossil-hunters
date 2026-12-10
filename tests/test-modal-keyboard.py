"""Check focus containment and restoration using real keyboard input."""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],
                                args=['--no-sandbox', '--disable-dev-shm-usage'])
    for width in (390, 1280):
        page = browser.new_page(viewport={'width': width, 'height': 720})
        page.add_init_script("""localStorage.setItem('fh-deep-v03', JSON.stringify({
            bank:300, layers:[0,1,2], museum:{0:1}, master:false
        }));""")
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        lab = page.locator('#lab')
        lab.focus()
        page.keyboard.press('Enter')
        modal = page.get_by_role('dialog')
        heading = modal.get_by_role('heading')
        expect(heading).to_be_focused()
        assert page.locator('main').evaluate('(main) => main.inert')
        leave = modal.get_by_role('button', name='Leave lab')
        page.keyboard.press('Shift+Tab')
        expect(leave).to_be_focused()
        page.keyboard.press('Tab')
        expect(modal.get_by_role('button', name='A', exact=True)).to_be_focused()
        modal.get_by_role('button', name='C', exact=True).focus()
        page.keyboard.press('Enter')
        expect(heading).to_have_text('Evidence confirmed')
        expect(heading).to_be_focused()
        page.keyboard.press('Escape')
        expect(modal).not_to_be_visible()
        expect(lab).to_be_focused()
        assert not page.locator('main').evaluate('(main) => main.inert')
        reset = page.locator('#reset')
        reset.focus()
        page.keyboard.press('Enter')
        expect(heading).to_have_text('Reset progress?')
        page.keyboard.press('Escape')
        expect(reset).to_be_focused()
        assert not errors, errors
        page.close()
    browser.close()
print('PASS: modal focus containment, question changes, and safe Escape on desktop and mobile.')
