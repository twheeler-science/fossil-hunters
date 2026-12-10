"""Chromium regression for sound-effect playback and independent controls."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    path=os.environ.get('CHROMIUM_PATH')
    browser=p.chromium.launch(**({'executable_path':path} if path else {}),
        args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
    page=browser.new_page(viewport={'width':414,'height':768})
    page.set_default_timeout(7000)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.add_init_script('Math.random=()=>0.5')
    page.goto(Path(sys.argv[1]).resolve().as_uri())
    btn=lambda name:page.get_by_role('button',name=name,exact=True)
    fx=lambda name:page.wait_for_function('n=>lastFx===n && audio.state==="running"',arg=name)
    drill=btn('▼ Drill')
    expect(btn('Sound Effects: on')).to_be_visible()
    assert page.evaluate('fxCount===0')
    drill.click();fx('drill')
    btn('Scan').click();fx('scan')
    for _ in range(3):
        drill.click()
        if page.locator('.discoveryDialog').is_visible(): btn('Continue').click()
    fx('find')
    btn('Return to base').click();fx('dock')
    btn('Enter Fossil Museum').click()
    btn('Move right').click();fx('step')
    btn('Case 1: Fern impression').click();fx('exhibit')
    btn('Back to base').click()
    btn('Voice: on').click()
    expect(btn('Sound Effects: on')).to_be_visible()
    expect(btn('Music: on')).to_be_visible()
    btn('Music: on').click()
    expect(btn('Voice: off')).to_be_visible()
    expect(btn('Sound Effects: on')).to_be_visible()
    page.locator('#effectsVolume').evaluate("(e)=>{e.value='49';e.dispatchEvent(new Event('input'))}")
    page.wait_for_function('fxTarget===.49')
    btn('Sound Effects: on').click()
    page.wait_for_function('!fxConnected')
    before=page.evaluate('fxCount')
    drill.click()
    assert page.evaluate('fxCount')==before
    expect(btn('Voice: off')).to_be_visible()
    expect(btn('Music: off')).to_be_visible()
    page.reload()
    expect(btn('Sound Effects: off')).to_be_visible()
    expect(page.locator('#effectsVolume')).to_have_value('49')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
    assert not errors,errors
    browser.close()
print('PASS: drill, scan, find, dock, steps, exhibits, and independent Voice, Music, Sound Effects toggles and saved effects volume.')
