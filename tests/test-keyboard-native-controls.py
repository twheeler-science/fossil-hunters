"""Check the return shortcut and native focus with real Chromium input."""
import os
import sys
from pathlib import Path
from playwright.sync_api import expect, sync_playwright


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.environ["CHROMIUM_PATH"],
        args=["--no-sandbox", "--disable-dev-shm-usage"],
    )
    for width in (1366, 320):
        page = browser.new_page(
            viewport={"width": width, "height": 820},
            has_touch=width < 600,
            is_mobile=width < 600,
        )
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script("Math.random = () => .99")
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        page.locator("#enterMine").click()
        depth = page.locator("#depth")
        log = page.locator("#log")
        summary = page.get_by_text("How to unlock areas", exact=True)
        summary.focus()
        page.keyboard.press("ArrowDown")
        expect(depth).to_have_text("0 m")
        page.keyboard.press("Space")
        expect(summary.locator("..")).to_have_attribute("open", "")

        page.locator("#world").focus()
        page.keyboard.press("ArrowDown")
        expect(depth).to_have_text("5 m")
        page.keyboard.down("Shift")
        page.keyboard.down("KeyR")
        expect(depth).to_have_text("0 m")
        expect(log).to_contain_text("Returned safely")
        report = log.inner_text()
        page.keyboard.down("KeyR")
        expect(log).to_have_text(report)
        page.keyboard.up("Shift")
        page.keyboard.down("KeyR")
        expect(log).to_have_text(report)
        page.keyboard.up("KeyR")
        page.keyboard.press("r")
        expect(log).to_have_text("Already at base.")

        page.locator("#curator").click()
        museum_summary = page.locator("#museumOrigin summary")
        museum_summary.focus()
        page.keyboard.press("Space")
        expect(page.locator("#museumOrigin")).to_have_attribute("open", "")
        nasa = page.get_by_role("link", name="Read about the real Steno at NASA", exact=False)
        nasa.focus()
        page.evaluate("""window.lastKeyboardEvent = null;
            window.addEventListener('keydown', event => {
              window.lastKeyboardEvent = {key: event.key, prevented: event.defaultPrevented};
            });""")
        for key in ("ArrowRight", "e", "Escape"):
            page.keyboard.press(key)
            assert page.evaluate("lastKeyboardEvent.prevented") is False, key
            expect(nasa).to_be_focused()
        expect(page.locator("#leaveMuseum")).to_be_visible()
        page.locator("#leaveMuseum").focus()
        page.keyboard.press("Escape")
        expect(page.locator("#leaveMuseum")).to_be_hidden()
        assert not errors, errors
        page.close()
    browser.close()
print("PASS: native disclosures and museum links, drill, and held/separate return keys at 1366 and 320 px.")
