"""Verify fictional outcrops, distractors, evidence, and Expedition 3 unlock."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os, sys

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
    for width in [1366,390]:
        page=browser.new_page(viewport={'width':width,'height':800},has_touch=width==390)
        page.set_default_timeout(6000)
        errors=[]
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.add_init_script("""Math.random=()=>.99;
              if (!localStorage.getItem('fh-deep-v03'))
                localStorage.setItem('fh-deep-v03',JSON.stringify({bank:0,master:true,expedition:1}));""")
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        btn=lambda n:page.get_by_role('button',name=n,exact=True)
        btn_mystery=btn('Rock-Layer Mystery')
        next_exp=page.locator('#expedition option[value="2"]')
        expect(btn_mystery).to_be_disabled()
        expect(next_exp).to_be_disabled()
        for _ in range(4):btn('▼ Drill').click()
        btn('Continue').click()
        btn('Return to base').click()
        start_bank=page.evaluate('state.bank')
        btn_mystery.click()
        practice=lambda:btn('Striped sandstone with shell X').click()
        practice()
        compare=page.locator('.outcropFigure')
        expect(compare).to_be_visible()
        expect(compare.locator('.outcropBed')).to_have_count(6)
        expect(compare.locator('.target')).to_contain_text('W2')
        if width==390 and len(sys.argv)>2:page.screenshot(path=sys.argv[2])
        for wrong in ('E1','E2'):
            btn(wrong).click()
            expect(page.get_by_text('Look for a layer',exact=False)).to_be_visible()
            expect(next_exp).to_be_disabled()
            assert page.evaluate('state.bank')==start_bank
            btn('Retry field check').click()
            practice()
        btn('E3').click()
        expect(compare).to_be_visible()
        btn('The rocks have the same name, so their fossils do not matter.').click()
        expect(next_exp).to_be_disabled()
        btn('Retry field check').click()
        practice()
        btn('E3').click()
        btn('Both layers are dark limestone and contain crinoid fragments.').click()
        btn('Return to mission board').click()
        assert page.evaluate('state.bank')==start_bank+180
        expect(btn_mystery).to_be_disabled()
        page.reload()
        expect(next_exp).to_be_enabled()
        assert page.evaluate('state.bank')==start_bank+180
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        assert not errors,errors
        page.close()
print('PASS: field specimen gate, visual outcrops, both near-misses, reasoning retry, one-time reward, expedition unlock and mobile layout.')
