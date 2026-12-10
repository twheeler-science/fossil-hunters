"""Real browser check for the discovery pause, illustrated art, and fact card."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if 'CHROMIUM_PATH' in os.environ else {}),
     args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 for width in (1366,390):
    t=b.new_page(viewport={'width':width,'height':780})
    t.add_init_script('Math.random=()=>0.5')
    t.goto(Path(sys.argv[1]).resolve().as_uri())
    btn=lambda name:t.get_by_role('button',name=name,exact=True)
    for _ in range(4): btn('▼ Drill').click()
    modal=t.get_by_role('dialog',name='Fern impression')
    expect(modal.get_by_role('img',name='Illustration of Fern impression')).to_be_visible()
    expect(modal.get_by_text('Game rarity: Common')).to_be_visible()
    expect(modal.get_by_text('Stratum A',exact=False)).to_be_visible()
    expect(modal.get_by_text('An impression preserves an imprint in rock.',exact=False)).to_be_visible()
    expect(btn('Continue')).to_be_focused()
    t.keyboard.press('Tab')
    expect(btn('Continue')).to_be_focused()
    before=t.locator('#fuel').inner_text()
    t.keyboard.press('ArrowDown')
    expect(t.locator('#depth')).to_have_text('20 m')
    expect(t.locator('#fuel')).to_have_text(before)
    assert t.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
    btn('Continue').press('Enter')
    expect(modal).to_be_hidden()
    expect(t.locator('#world')).to_be_focused()
    expect(t.locator('#depth')).to_have_text('20 m')
    for _ in range(8): btn('▼ Drill').click()
    expect(t.get_by_role('dialog',name='Ammonite')).to_be_visible()
    btn('Continue').click()
    btn('Return to base').click()
    btn('Enter Fossil Museum').click()
    expect(btn('Case 3: Ammonite')).to_be_visible()
    t.close()
 b.close()
print('PASS: desktop and narrow-width fossil cards, fact and rarity, pause without fuel/depth change, focus, Continue, and museum banking.')
