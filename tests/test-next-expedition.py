"""Browser coverage for visible next steps and the existing unlock gates."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os, sys

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
    for width in [1366,390]:
        page=browser.new_page(viewport={'width':width,'height':800},has_touch=width==390)
        page.set_default_timeout(6500)
        errors=[]
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.add_init_script('Math.random=()=>.99')
        page.goto(Path(sys.argv[1]).resolve().as_uri())
        btn=lambda n:page.get_by_role('button',name=n,exact=True)
        action=lambda n:page.locator('#nextExpeditionActions').get_by_role('button',name=n,exact=True)
        banner=page.locator('#nextExpeditionText')
        btn('Start Drilling').click()
        expect(banner).to_contain_text('0/3 layers logged')
        page.get_by_text('How to unlock areas',exact=True).click()
        expect(page.locator('#expeditionUnlockList')).to_contain_text('Between the Marks: Locked. Finish the Rock-Layer Mystery')
        expect(page.locator('#expeditionUnlockList')).to_contain_text('Petrified Forest: Locked. Earn the Deep Survey Permit')
        page.get_by_text('How to unlock areas',exact=True).click()
        for _ in range(4):btn('▼ Drill').click()
        btn('Continue').click()
        btn('Return to base').click()
        expect(banner).to_contain_text('1/3 layers logged')
        expect(banner).to_contain_text('layers B, C')
        # Load saved field evidence for the other layers; do all research and Canyon play through the UI.
        page.evaluate("const s=JSON.parse(localStorage.getItem('fh-deep-v03')); s.layers=[0,1,2]; localStorage.setItem('fh-deep-v03',JSON.stringify(s))")
        page.reload()
        btn('Continue Expedition').click()
        expect(banner).to_contain_text('All 3 layers logged')
        action('Open Research Lab').click()
        for label in ['C','Continue','C lies below A and B','Continue','No, it establishes relative order','Continue','Begin independent check','J','P is older than Q']:
            btn(label).click()
        expect(page.get_by_role('dialog')).to_contain_text('Across the Canyon and Petrified Forest are open')
        page.get_by_role('dialog').get_by_role('button',name='Across the Canyon',exact=True).click()
        expect(banner).to_contain_text('Bring a fossil back safely')
        expect(page.locator('#expedition option[value="2"]')).to_be_disabled()
        for _ in range(4):btn('▼ Drill').click()
        btn('Continue').click()
        btn('Return to base').click()
        expect(banner).to_contain_text('Fossil logged')
        action('Open Rock-Layer Mystery').click()
        for label in ['Striped sandstone with shell X','E3','Both layers are dark limestone and contain crinoid fragments.']:
            btn(label).click()
        btn('Go to Between the Marks').click()
        expect(page.locator('#expedition')).to_have_value('2')
        expect(banner).to_contain_text('Bring a fossil back safely')
        page.reload()
        btn('Continue Expedition').click()
        expect(page.locator('#expedition')).to_have_value('2')
        expect(page.locator('#expedition option[value="3"]')).to_be_enabled()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        # Simulate the last untouched fossil without drilling hundreds of unrelated tiles.
        page.evaluate("for(const row of grid)for(const tile of row)tile.f=-1; grid[1][10].f=0")
        btn('▼ Drill').click()
        expect(page.get_by_role('dialog')).to_contain_text('last fossil you could reach')
        btn('Continue').click()
        btn('Return to base').click()
        expect(page.get_by_role('dialog')).to_contain_text('Survey site cleared')
        expect(page.get_by_role('dialog')).to_contain_text('Finish the field check')
        page.get_by_role('dialog').get_by_role('button',name='New survey site',exact=True).click()
        expect(page.get_by_role('dialog')).to_be_hidden()
        assert page.evaluate('siteFossilsRemain()')
        assert not errors,errors
        page.close()
print('PASS desktop and 390 px touch: clean start, bank a fossil, saved-layer checkpoint, Research unlock, direct Canyon launch, real Canyon specimen/check, direct next area and reload.')
