"""Regression for the separate Workshop, price, permit, controls, and saved rig."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os, sys

with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox','--disable-dev-shm-usage'])
    t=b.new_page(viewport={'width':1366,'height':768})
    err=[]
    t.on('pageerror', lambda e: err.append(str(e)))
    t.add_init_script("""Math.random=()=>.99;
        if(!localStorage.getItem('fh-deep-v03')) localStorage.setItem('fh-deep-v03',JSON.stringify({bank:330,master:false}));""")
    t.goto(Path(sys.argv[1]).resolve().as_uri())
    btn=lambda n:t.get_by_role('button',name=n,exact=True)
    workshop=t.get_by_role('region',name='Rig Workshop')
    expect(workshop).to_be_hidden()
    btn('▼ Drill').click()
    expect(btn('Enter Rig Workshop')).to_be_disabled()
    btn('Return to base').click()
    btn('Enter Rig Workshop').click()
    expect(workshop).to_be_visible()
    assert t.evaluate("musicZone()==='workshop'")
    expect(t.locator('#world')).to_be_hidden()
    t.keyboard.press('ArrowDown')
    expect(t.locator('#depth')).to_have_text('0 m')
    btn('Scanner: upgrade for 120 RC').click()
    expect(t.get_by_role('status')).to_have_text('Scanner upgraded to level 2.')
    expect(btn('Scanner: deep survey permit needed')).to_be_disabled()
    btn('Fuel tank: upgrade for 150 RC').click()
    expect(t.locator('#workshopBank')).to_have_text('Available: 60 research credits (RC)')
    expect(t.locator('#fuel')).to_have_text('135 / 135')
    expect(btn('Drill power: upgrade for 180 RC')).to_be_disabled()
    expect(t.locator('#shopRig')).to_have_attribute('data-scanner','true')
    expect(t.locator('#shopRig')).to_have_attribute('data-tank','true')
    if len(sys.argv)>2:
        workshop.screenshot(path=sys.argv[2])
    t.keyboard.press('Escape')
    expect(btn('Enter Rig Workshop')).to_be_focused()
    expect(t.locator('#world')).to_be_visible()
    t.set_viewport_size({'width':390,'height':820})
    t.reload()
    btn('Enter Rig Workshop').click()
    expect(t.locator('#workshopBank')).to_have_text('Available: 60 research credits (RC)')
    expect(t.locator('#shopRig')).to_have_attribute('data-scanner','true')
    assert t.evaluate('cameraFor(x,y,state.scanner).zoom')==2
    assert t.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    btn('Back to base').click()
    btn('Enter Fossil Museum').click()
    expect(t.get_by_text('Why the name Steno Institute?')).to_be_visible()
    assert not err,err
print('PASS: base-only garage, upgrades/credits, permit gate, scanner zoom, saved state, keyboard exit, narrow layout, museum still accessible.')
