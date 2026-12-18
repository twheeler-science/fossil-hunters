"""Exercise the visible canvas and drill while changing browser motion preference."""
import os
import sys
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

url = Path(sys.argv[1]).resolve().as_uri()
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.environ['CHROMIUM_PATH'],
        args=['--no-sandbox', '--disable-dev-shm-usage'],
    )
    for width in (1366, 320):
        page = browser.new_page(viewport={'width': width, 'height': 720},
                                has_touch=width == 320, reduced_motion='reduce')
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url)
        page.locator('#enterMine').click()
        canvas = page.locator('#world')
        expect(canvas).to_be_visible()

        def frame():
            return canvas.evaluate('(canvas) => canvas.toDataURL()')

        page.wait_for_function("document.querySelector('#world').getContext('2d').getImageData(0, 0, 1, 1).data[3] > 0")
        still = frame()
        page.wait_for_timeout(360)
        assert frame() == still, 'Decorative motion continued with reduced motion'

        drill = page.get_by_role('button', name='▼ Drill', exact=True)
        drill.tap() if width == 320 else page.keyboard.press('ArrowDown')
        page.wait_for_function("(previous) => document.querySelector('#world').toDataURL() !== previous", arg=still)
        at_depth = frame()
        page.wait_for_timeout(360)
        assert frame() == at_depth, 'Drill dust continued with reduced motion'

        page.emulate_media(reduced_motion='no-preference')
        page.wait_for_function("(previous) => document.querySelector('#world').toDataURL() !== previous", arg=at_depth)
        page.emulate_media(reduced_motion='reduce')
        page.wait_for_function("(previous) => document.querySelector('#world').toDataURL() === previous", arg=at_depth)
        assert not errors, errors
        page.close()
    browser.close()
print('PASS: reduced-motion drill visuals and live preference changes at 1366 and 320 px.')
