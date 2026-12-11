"""Verify Canyon switching and actual core tradeoffs, not just the labels."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os, sys

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
    for width in (1366,390):
        page=browser.new_page(viewport={'width':width,'height':850},has_touch=width==390)
        errors=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.add_init_script("""Math.random=()=>.99;
        if (!localStorage.getItem('fh-deep-v03')) localStorage.setItem('fh-deep-v03',JSON.stringify({
            bank:300,master:true,expedition:1,rig:'starter',rigUpgrades:{starter:{hold:1},scout:{},bore:{}}
        }));""")
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        b=lambda label:page.get_by_role('button',name=label,exact=True)
        card=lambda id:page.locator('#equipAtCanyon-'+id).locator('..')
        overlay=page.get_by_role('dialog')
        drill=b('▼ Drill')
        def dig(n):
            for _ in range(n):
                drill.click()
                if overlay.is_visible():b('Continue').click()
        b('Continue Expedition').click()
        if width==390:page.get_by_text('Compare and equip rigs',exact=True).click()
        expect(card('starter')).to_contain_text('25 m scan · 8 cargo slots')
        expect(card('starter')).to_contain_text('Move east at the 110 m crossing')
        expect(card('scout')).to_contain_text('40 m scan · 5 cargo slots')
        expect(card('scout')).to_contain_text('Scan from the center shaft at 110 m')
        expect(card('bore')).to_contain_text('25 m scan · 4 cargo slots')
        site=page.evaluate('site')
        page.locator('#westTrail').click()
        dig(7)
        expect(page.locator('#cargo')).to_contain_text('1')
        expect(page.locator('#canyonRigChoices')).to_be_hidden()
        b('Return to base').click()
        credits=page.evaluate('state.bank')
        b('Equip Scout at camp').click()
        assert page.evaluate('site')==site
        assert page.evaluate('grid[7][7].open')
        assert page.evaluate('state.bank')==credits
        expect(b('Equipped: Scout')).to_be_focused()
        dig(22)
        b('Scan').click()
        expect(page.locator('#scanRoutes')).to_contain_text('Optional deep pocket')
        assert page.evaluate('findSurveySignals().pair.some(s=>s.deepSurvey)')
        b('Return to base').click()
        b('Equip Deep Bore at camp').click()
        page.locator('#eastTrail').click()
        dig(27)
        expect(page.locator('#depth')).to_have_text('135 m')
        b('Return to base').click()
        assert page.evaluate('state.canyonBonus')
        b('Equip Trail Rig at camp').click()
        expect(card('starter')).to_contain_text('8 cargo slots')
        page.reload()
        b('Continue Expedition').click()
        if width==390:page.get_by_text('Compare and equip rigs',exact=True).click()
        expect(b('Equipped: Trail Rig')).to_be_visible()
        expect(card('starter')).to_contain_text('8 cargo slots')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        assert not errors,errors
        page.close()
print('PASS desktop and touch: Trail banks west fossil; Scout spots pocket from center; Deep Bore retrieves east bonus; no-cost swaps keep the map and separate upgrades.')
