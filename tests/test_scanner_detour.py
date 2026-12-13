"""Exercise real Scan and movement through a forced multi-turn route in Chromium."""
from pathlib import Path
import os
import sys

from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ["CHROMIUM_PATH"], args=["--no-sandbox"])
    for width in (1366, 320):
        page = browser.new_page(viewport={"width": width, "height": 820},
                                has_touch=width < 600, is_mobile=width < 600)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(Path(sys.argv[1]).resolve().as_uri())

        def press(name):
            button = page.get_by_role("button", name=name, exact=True)
            (button.tap if width < 600 else button.click)()

        press("Start Drilling")
        # Only one corridor, with three turns; neither standard ordering can find it.
        page.evaluate("""() => {
          grid.forEach(row=>row.forEach(t=>Object.assign(t,{blocked:true,f:-1,hard:1,open:false})));
          for(const [c,r] of [[10,2],[11,2],[11,3],[12,3],[13,3],[13,4]])
            grid[r][c].blocked=false;
          grid[4][13].f=0;
          x=10;y=2;fuel=40;refresh();
        }""")
        press("Scan")
        expect(page.locator("#scanRoutes")).to_contain_text(
            "1 right, then 1 down, then 2 right, then 1 down · 7.2 fuel needed, 38 left.")
        press("▼ Drill")
        assert page.evaluate("x===10 && y===2 && fuel===38")
        # Intermediate fossil would fill the last slot; do not advertise that route.
        assert page.evaluate("""() => {
          grid[2][11].f=0;
          cargo=Array.from({length:cap()-1},()=>({id:0,l:0}));
          const blocked=surveyRoute(13,4).blocked;
          grid[2][11].f=-1;cargo=[];
          return !!blocked;
        }""")
        for name in ("Right ▶", "▼ Drill", "Right ▶", "Right ▶", "▼ Drill"):
            press(name)
        expect(page.get_by_role("dialog")).to_be_visible()
        assert page.evaluate("x===13 && y===4 && cargo.length===1 && fuel===33")
        press("Continue")
        press("Return to base")
        expect(page.locator("#log")).to_contain_text("Returned safely")
        assert page.evaluate("state.museum[0]===1")
        assert not errors, errors
        page.close()
    browser.close()
print("PASS: multi-turn Scan route, blocked movement, cargo limits, and actual safe recovery on desktop and emulated touch.")
