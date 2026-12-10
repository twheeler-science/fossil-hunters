"""Verify locked workshop upgrades are helpful without spending credits."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for count,width in [(0,390),(1,1366),(3,390)]:
  page=b.new_page(viewport={'width':width,'height':810},has_touch=width<450)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.add_init_script(f"localStorage.setItem('fh-deep-v03',JSON.stringify({{bank:1000,drill:1,tank:1,hold:1,scanner:1,layers:{list(range(count))}}}));")
  page.goto(Path(sys.argv[1]).resolve().as_uri())
  btn=lambda label:page.get_by_role('button',name=label,exact=True)
  def act(control):
   if width<450:control.tap()
   else:control.press('Enter')
  btn('Enter Rig Workshop').click()
  for key,title,cost in [('drill','Drill power',360),('tank','Fuel tank',300),('hold','Cargo rack',280),('scanner','Scanner',240)]:
   target=page.locator('#upgrade-'+key)
   expect(target).to_have_text('How to unlock')
   expect(target).to_be_enabled()
   act(target)
   box=page.get_by_role('dialog')
   expect(box.get_by_role('heading',name=title+' · level 3')).to_be_visible()
   expect(box).to_contain_text('Required: Deep Survey Permit')
   expect(box).to_contain_text(str(count)+' of 3 layers')
   expect(box).to_contain_text(str(cost)+' RC')
   assert page.evaluate('state.bank===1000&&state.scanner===1')
   act(btn('Stay in Workshop'))
   expect(target).to_be_focused()
  act(page.locator('#upgrade-scanner'))
  if count<3:
   act(btn('Back to mine'))
   expect(page.locator('#world')).to_be_focused()
   expect(page.locator('#log')).to_contain_text(str(count)+'/3')
  else:
   act(btn('Open Research Lab'))
   expect(page.get_by_role('dialog')).to_contain_text('Guided investigation')
   for n in ['C','Continue','C lies below A and B','Continue','No, it establishes relative order','Continue','Begin independent check','J','P is older than Q','Return to workshop']:
    btn(n).click()
   expect(page.locator('#upgrade-scanner')).to_have_text('240 RC')
   act(page.locator('#upgrade-scanner'))
   assert page.evaluate('state.bank===1110&&state.scanner===2&&state.master')
  assert not errors,errors
 b.close()
print('PASS: all four upgrade explanations, 0/1/3 layer progress, keyboard/touch, focus and no-charge behavior, Research Lab handoff, purchase after unlock.')
