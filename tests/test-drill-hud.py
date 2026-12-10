"""Verify the sticky drill HUD through actual UI actions."""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
    for width,height in [(1366,768),(390,820),(320,640)]:
        page=browser.new_page(viewport={'width':width,'height':height})
        page.add_init_script('Math.random=()=>.99')
        errors=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        button=lambda name:page.get_by_role('button',name=name,exact=True)
        expect(page.get_by_role('region',name='Drill dashboard')).to_be_visible()
        expect(page.locator('#depth')).to_have_text('0 m')
        expect(page.locator('#fuel')).to_have_text('100 / 100')
        page.evaluate("window.scrollBy(0,document.querySelector('.drillHud').getBoundingClientRect().top+30)")
        assert abs(page.locator('.drillHud').bounding_box()['y'])<2
        for _ in range(4):button('▼ Drill').click()
        expect(page.get_by_role('dialog')).to_be_visible()
        button('Continue').click()
        expect(page.locator('#depth')).to_have_text('20 m')
        expect(page.locator('#hudLayer')).to_have_text('Stratum A')
        expect(page.locator('#fuel')).to_have_text('96 / 100')
        expect(page.locator('#cargo')).to_have_text('1/5')
        expect(page.locator('#hudCargoNote')).to_have_text('4 slots free')
        assert page.locator('#hudReserveMark').is_visible()
        if len(sys.argv)>2 and width==390:
            page.evaluate("window.scrollBy(0,document.querySelector('.drillHud').getBoundingClientRect().top+30)")
            page.screenshot(path=sys.argv[2])
        page.evaluate('fuel=7;refresh()')
        expect(page.locator('#hudFuelNote')).to_have_text('Return soon')
        page.evaluate('fuel=1;cargo=Array.from({length:cap()},()=>({id:0,l:0}));refresh()')
        expect(page.locator('#hudFuelNote')).to_have_text('Below return reserve')
        expect(page.locator('#hudCargoNote')).to_have_text('Hold full')
        button('Return to base').click()
        expect(page.locator('#fuel')).to_have_text('100 / 100')
        expect(page.locator('#cargo')).to_have_text('0/5')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        assert not errors,errors
        page.close()
print('PASS: sticky HUD, real drill/fossil updates, reserve warning, full hold, return reset and 320/390px layout.')
