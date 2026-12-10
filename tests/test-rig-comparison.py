"""Workshop comparison uses each rig's saved spec before equipping."""
from pathlib import Path
import os, sys
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
    for width, unlocked in [(1280,False),(390,True)]:
        page=b.new_page(viewport={'width':width,'height':750},has_touch=width==390)
        seed='''{bank:800,master:MASTER,rig:"starter",rigUpgrades:{starter:{drill:1,tank:1,hold:1,scanner:1},scout:{scanner:2},bore:{drill:2,tank:2}}}'''.replace('MASTER',str(unlocked).lower())
        page.add_init_script("if(!localStorage.getItem('fh-deep-v03'))localStorage.setItem('fh-deep-v03',JSON.stringify("+seed+"))")
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        page.locator('#enterMine').click()
        page.get_by_role('button',name='Enter Rig Workshop').click()
        expect(page.locator('#rig-readout-starter')).to_contain_text('40 m scan · 8 cargo')
        scout=page.locator('#chooseRig-scout')
        if not unlocked:
            expect(scout).to_be_disabled()
            expect(scout).to_contain_text('Starting setup: 40 m scan · 5 cargo')
            expect(scout).to_contain_text('+12% fuel in rock')
        else:
            expect(scout).to_contain_text('70 m scan · 5 cargo')
            bore=page.locator('#chooseRig-bore')
            expect(bore).to_contain_text('170 fuel · Drill level 3')
            expect(bore).to_have_accessible_description(__import__('re').compile('−25% fuel in rock at the same drill level'))
            assert page.evaluate('state.rig==="starter" && state.bank===800')
            bore.tap()
            expect(page.locator('#rigStats')).to_contain_text('25 m scan · 4 cargo slots · 170 fuel')
            expect(bore).to_be_focused()
            page.get_by_role('button',name='Fuel tank: upgrade for 450 RC',exact=True).tap()
            expect(bore).to_contain_text('205 fuel · Drill level 3')
            expect(scout).to_contain_text('100 fuel · Drill level 1')
            page.reload()
            page.locator('#enterMine').click()
            page.get_by_role('button',name='Enter Rig Workshop').click()
            expect(bore).to_contain_text('205 fuel · Drill level 3')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        assert not errors, errors
        page.close()
    b.close()
print('PASS: starting/saved stats, accessible tradeoff, previews do not equip or spend, touch equip, upgrade and reload at 390 and 1280px')
