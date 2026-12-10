"""UI smoke for the gallery. Optionally pass a privately bundled HTML with voice."""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

html = Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).parent.parent/'index.html')
with sync_playwright() as p:
    path = os.environ.get('CHROMIUM_PATH')
    browser = p.chromium.launch(**({'executable_path': path} if path else {}),
        args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
    for width in (1366, 414):
        page=browser.new_page(viewport={'width':width,'height':768})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.add_init_script('Math.random=()=>0.5')
        page.goto(html.resolve().as_uri())
        btn=lambda name:page.get_by_role('button',name=name,exact=True)
        has_voice=btn('Voice: on').count()==1 and btn('Voice: on').is_enabled()
        assert page.get_by_role('button',name='Recordings & captions').count()==0
        if has_voice:
            expect(btn('Voice: on')).to_have_attribute('aria-pressed','true')
            assert page.evaluate('voiceClip === null')
        for _ in range(4):
            btn('▼ Drill').click()
            if page.locator('.discoveryDialog').is_visible(): btn('Continue').click()
        assert btn('Enter Fossil Museum').is_disabled()
        if has_voice:
            page.wait_for_function('voiceClip && voiceClip.currentTime > .04')
            expect(page.locator('#caption')).to_contain_text('Steno Institute')
        btn('Return to base').click()
        btn('Enter Fossil Museum').click()
        expect(page.get_by_role('heading',name='Fossil Museum')).to_be_visible()
        expect(page.locator('#mineScene')).to_be_hidden()
        expect(page.locator('#galleryMilestone')).to_contain_text('1 / 8')
        if has_voice:
            expect(page.locator('#caption')).to_have_text('Welcome back to the museum!')
        page.keyboard.press('ArrowRight')
        expect(page.locator('#galleryPosition')).to_have_text('At case 2 of 8.')
        page.keyboard.press('e')
        expect(page.locator('#exhibitTitle')).to_have_text('Empty exhibit case')
        btn('Case 1: Fern impression').click()
        expect(page.locator('#exhibitText')).to_contain_text('stratum A')
        page.keyboard.press('ArrowDown')
        expect(page.locator('#galleryPosition')).to_have_text('At case 5 of 8.')
        page.keyboard.press('Escape')
        expect(page.locator('#gallery')).to_be_hidden()
        expect(page.locator('#mineScene')).to_be_visible()
        if has_voice:
            btn('Voice: on').click()
            expect(btn('Voice: off')).to_have_attribute('aria-pressed','false')
        page.reload()
        if has_voice:
            expect(btn('Voice: off')).to_be_visible()
            btn('Voice: off').click()
            expect(btn('Voice: on')).to_be_visible()
        btn('Enter Fossil Museum').click()
        expect(page.get_by_role('button',name='Case 1: Fern impression')).to_be_visible()
        assert not errors,errors
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
        page.close()
    browser.close()
print('PASS: two viewport widths; museum movement, empty and cataloged cases, saved specimens, exit and context-gated voice.')
