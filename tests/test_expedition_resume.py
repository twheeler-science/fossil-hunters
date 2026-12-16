"""Real Chromium progression from an empty profile; never modify game state."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os,sys
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [1366,320]:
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
    expect(page.locator('#drillObjective')).to_have_text('Return to base to save these finds.')
    expect(page.locator('#campNext')).to_be_hidden()
  press('Return to base')
  expect(dialog).to_contain_text('First Descent surveyed')
  expect(dialog).to_contain_text('don’t need to excavate')
  assert page.evaluate('state.layers.join(",")==="0,1,2" && state.safeRuns===1')
  initial_finds=page.evaluate('JSON.stringify(state.museum)')
  initial_bank=page.evaluate('state.bank')
  def resume_at(label):
   page.reload()
   expect(page.locator('#welcomeAssignment')).to_contain_text(label)
   expect(page.locator('#welcomeMeta')).to_contain_text('Unbanked cargo and tunnels do not carry over.')
   press('Continue Expedition')
   dock=page.locator('#campNext')
   expect(dock).to_have_text(label)
   expect(dock).to_be_focused()
   assert dock.evaluate('e=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth}')
   expect(dialog).to_be_hidden()
   return dock
  dock=resume_at('Start field check')
  assert page.evaluate('state.bank')==initial_bank
  assert page.evaluate('JSON.stringify(state.museum)')==initial_finds
  dock.click()
  layers=dialog.get_by_role('list',name='Rock layers from top to bottom')
  expect(layers.get_by_role('listitem')).to_have_text(['Layer K','Layer M','Layer J'])
  assert layers.evaluate('e=>{const r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth}')
  press('K')
  expect(dialog).to_contain_text('Revisit the evidence')
  dialog.get_by_role('button',name='Return to base',exact=True).click()
  expect(dock).to_be_focused()
  dock.click();press('J')
  expect(layers.get_by_role('listitem')).to_have_text(['Layer Q','Layer P'])
  press('P is older than Q')
  expect(dialog).to_contain_text('Expedition 2 unlocked')
  assert page.evaluate('state.bank')==initial_bank+350
  dock=resume_at('Launch Across the Canyon')
  assert page.evaluate('state.bank')==initial_bank+350
  assert page.evaluate('JSON.stringify(state.museum)')==initial_finds
  dock.click()
  assert page.evaluate('state.bank')==initial_bank+350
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
  resume_at('Open Rock-Layer Mystery')
  expect(page.locator('#expedition')).to_have_value('1')
  expect(page.locator('#drillObjective')).to_contain_text('Rock-Layer Mystery')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  assert not errors,errors
  print(f'PASS {width}px: real fossils, interrupted field check, interrupted permit, one payout, Canyon resume')
  page.close()
