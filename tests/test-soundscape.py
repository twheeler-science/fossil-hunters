"""Chromium checks for the area tracks with the bundled recordings."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    path=os.environ.get('CHROMIUM_PATH')
    browser=p.chromium.launch(**({'executable_path':path} if path else {}),
        args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
    page=browser.new_page(viewport={'width':1366,'height':768})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.add_init_script('Math.random=()=>.5')
    page.goto(Path(sys.argv[1]).resolve().as_uri())
    btn=lambda name:page.get_by_role('button',name=name,exact=True)
    zone=lambda z:page.wait_for_function('z=>musicTheme===z && musicNotes.size>0',arg=z)
    expect(btn('Voice: on')).to_be_visible()
    expect(btn('Music: on')).to_be_visible()
    assert page.evaluate('musicCtx===null && voiceClip===null')
    btn('◀ Left').click()
    zone('base')
    btn('Right ▶').click()
    btn('▼ Drill').click()
    zone('mine')
    page.wait_for_function('voiceClip && voiceClip.currentTime>.03 && lastMusicGain<.1')
    btn('Voice: on').click()
    page.wait_for_function('lastMusicGain>.2 && voiceClip.paused')
    for _ in range(22):
        btn('▼ Drill').click()
        if page.locator('.discoveryDialog').is_visible(): btn('Continue').click()
    btn('Return to base').click()
    zone('base')
    btn('Research lab').click()
    zone('research')
    btn('Leave lab').click()
    btn('Enter Fossil Museum').click()
    zone('museum')
    page.locator('#musicVolume').evaluate("(e)=>{e.value='46';e.dispatchEvent(new Event('input'))}")
    page.wait_for_function('lastMusicGain===.46')
    btn('Music: on').click()
    page.wait_for_function('lastMusicGain===0')
    page.reload()
    expect(btn('Music: off')).to_be_visible()
    expect(btn('Voice: off')).to_be_visible()
    expect(page.locator('#musicVolume')).to_have_value('46')
    assert not errors,errors
    browser.close()
print('PASS: all four music areas, first-interaction start and voice, voice ducking, mute, and volume persistence.')
