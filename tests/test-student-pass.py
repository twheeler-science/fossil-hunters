"""Interaction, responsive layout and route-estimate regressions for the student pass."""
from pathlib import Path
import os, re, sys
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
    for w,h in [(1280,720),(390,844)]:
        page = b.new_page(viewport={'width':w,'height':h},has_touch=w<500, is_mobile=w<500)
        errors=[]
        page.on('pageerror',lambda error: errors.append(str(error)))
        page.add_init_script('Math.random=()=>.99;')
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        button=lambda n:page.get_by_role('button',name=n,exact=True)
        panel=page.locator('#scanRoutes')
        pos=page.evaluate("""() => {
            const rect=id=>document.getElementById(id).getBoundingClientRect();
            return {dock:rect('drillDock').toJSON(), hud:rect('fuel').toJSON(),
                    canvas:rect('world').toJSON(), job:rect('firstDrillJob').toJSON(),
                    height:innerHeight,
                    afterCanvas:document.getElementById('world').nextElementSibling.id==='drillDock'};
        }""")
        assert pos['afterCanvas'] and pos['dock']['bottom']<=pos['height']+1, pos
        assert pos['hud']['bottom'] < pos['dock']['top'] and pos['job']['bottom'] < pos['canvas']['top'], pos
        assert page.evaluate("getComputedStyle(document.querySelector('#drillDock')).position")=='sticky'
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        if len(sys.argv)>2: page.screenshot(path=f'{sys.argv[2]}/start-{w}.png')
        button('Scan').click()
        expect(panel).to_contain_text('25 m')
        expect(panel).to_contain_text('2 left, then 2 down · 3.8 fuel needed, 98 left')
        expect(panel).to_contain_text('3 right, then 4 down · 7.3 fuel needed, 98 left')
        if len(sys.argv)>2: page.screenshot(path=f'{sys.argv[2]}/scan-{w}.png')
        for name in ['◀ Left','◀ Left','▼ Drill','▼ Drill']: button(name).click()
        expect(page.locator('.discoveryDialog')).to_contain_text('Fern impression')
        button('Continue').click()
        expect(panel).to_contain_text('Specimen collected')
        assert '98 left' not in panel.inner_text()
        button('Return to base').click()
        expect(panel).to_be_hidden()
        expect(page.locator('#firstDrillJob')).to_be_hidden()
        page.keyboard.down('ArrowDown')
        try: expect(page.locator('#depth')).not_to_have_text('0 m',timeout=1600)
        finally: page.keyboard.up('ArrowDown')
        if button('Continue').is_visible(): button('Continue').click()
        page.keyboard.press('r')
        expect(page.locator('#depth')).to_have_text('0 m')
        page.evaluate('fuel=8;refresh()')
        button('Scan').click()
        expect(panel).to_contain_text('Not enough. Return to base.')
        button('Return to base').click()
        expect(page.locator('#fuel')).to_have_text('100 / 100')
        page.evaluate('state.bank=120;refresh()')
        button('Enter Rig Workshop').click()
        expect(page.locator('#drillDock')).to_be_hidden()
        button('Scanner: upgrade for 120 RC').click()
        button('Back to base').click()
        expect(page.locator('#drillDock')).to_be_visible()
        button('Scan').click()
        expect(panel).to_contain_text('40 m')
        if w<500:
            page.evaluate('state.master=true; state.completed=[1]; state.expedition=2; state.evidence=[2]; refresh()')
            button('Field check').tap()
            expect(button('30 million years')).to_be_disabled()
            button('2 inches, Fossil A').tap()
            button('5 inches, Fossil B').tap()
            expect(button('30 million years')).to_be_enabled()
            if len(sys.argv)>2: page.screenshot(path=f'{sys.argv[2]}/ruler-{w}.png')
            button('30 million years').tap()
            button('1 inch, Event A').tap()
            button('5 inches, Event B').tap()
            button('20 million years').tap()
            button('Return to mission board').tap()
            expect(page.locator('#mission')).to_contain_text('Expedition complete')
        assert not errors,errors
        page.close()
    print('Passed Chromium 1280×720 and 390×844: bottom dock, gauges, routes, fuel/return, scanner upgrade, keyboard, and touch ruler.')
