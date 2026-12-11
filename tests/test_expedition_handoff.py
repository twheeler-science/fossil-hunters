"""Real Chromium progression from an empty profile; never modify game state."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os,sys
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [1366,390,320]:
  page=b.new_page(viewport={'width':width,'height':800},has_touch=width<600,is_mobile=width<600,device_scale_factor=1)
  page.set_default_timeout(7000)
  errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
  page.add_init_script('Math.random=()=>.99')
  page.goto(Path(sys.argv[1]).resolve().as_uri())
  button=lambda name: page.get_by_role('button',name=name,exact=True)
  dialog=page.get_by_role('dialog')
  press=lambda name: (button(name).tap() if width<600 else button(name).click())
  press('Start Drilling')
  expect(page.locator('#drillObjective')).to_contain_text('0/3 logged')
  for i in range(1,24):
   press('▼ Drill')
   if i in [4,12,23]:
    expect(dialog).to_be_visible()
    press('Continue')
  press('Return to base')
  expect(dialog).to_contain_text('First Descent surveyed')
  expect(dialog).to_contain_text('don’t need to excavate')
  assert page.evaluate('state.layers.join(",")==="0,1,2" && state.safeRuns===1')
  initial_finds=page.evaluate('JSON.stringify(state.museum)')
  dialog.get_by_role('button',name='Start field check',exact=True).click();press('J');press('P is older than Q')
  expect(dialog).to_contain_text('Expedition 2 unlocked')
  expect(button('Launch Next Expedition')).to_be_visible()
  assert page.evaluate('JSON.stringify(state.museum)')==initial_finds
  press('Launch Next Expedition')
  expect(page.locator('#expedition')).to_have_value('1')
  expect(page.locator('#drillObjective')).to_contain_text('Choose a route')
  expect(page.locator('#westTrail')).to_be_visible()
  expect(page.locator('#eastTrail')).to_be_visible()
  page.locator('#westTrail').click()
  for _ in range(7): press('▼ Drill')
  expect(dialog).to_be_visible()
  press('Continue');press('Return to base')
  expect(page.locator('#drillObjective')).to_contain_text('Rock-Layer Mystery')
  assert page.evaluate('state.expedition===1 && state.evidence.includes(1) && state.safeRuns===2')
  page.reload();press('Continue Expedition')
  expect(page.locator('#expedition')).to_have_value('1')
  expect(page.locator('#drillObjective')).to_contain_text('Rock-Layer Mystery')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  assert not errors,errors
  print(f'PASS {width}px: actual A/B/C finds → safe return → check → launch → Canyon fossil → reload')
  page.close()
