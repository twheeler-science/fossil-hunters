"""Compare Scout and Deep Bore on the same canyon geometry with browser inputs."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
url=Path(sys.argv[1]).resolve().as_uri()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
 def run(seed=None,mobile=False):
  page=b.new_page(viewport={'width':390 if mobile else 1280,'height':844 if mobile else 720},has_touch=mobile)
  page.add_init_script('Math.random=()=>.99;')
  if seed:page.add_init_script("if(!localStorage.getItem('fh-deep-v03'))localStorage.setItem('fh-deep-v03',JSON.stringify("+seed+"))")
  page.set_default_timeout(5000)
  page.goto(url)
  return page
 def btn(page,n):return page.get_by_role('button',name=n,exact=True)
 def click(page,n):btn(page,n).click()
 def drill(page,n='▼ Drill',count=1):
  for _ in range(count):
   click(page,n)
   if btn(page,'Continue').is_visible():click(page,'Continue')
 locked=run()
 click(locked,'Enter Rig Workshop')
 expect(locked.locator('#chooseRig-scout')).to_be_disabled()
 expect(locked.locator('#chooseRig-bore')).to_be_disabled()
 locked.locator('#paintCollection summary').click(); expect(locked.locator('.paintCard[data-rarity=chroma]')).to_contain_text('Locked')
 locked.close()
 lev={}
 for rig,scan,slots in [('scout',40,5),('bore',25,4)]:
  q=run('{bank:750,master:true,expedition:1}',rig=='scout')
  errors=[]
  q.on('pageerror',lambda e:errors.append(str(e)))
  click(q,'Enter Rig Workshop');q.locator('#chooseRig-'+rig).click()
  expect(q.locator('#rigStats')).to_contain_text(f'{scan} m scan · {slots} cargo slots')
  expect(q.locator('#chooseRig-'+rig)).to_have_attribute('aria-pressed','true')
  assert q.evaluate('state.bank===750')
  click(q,'Back to base');drill(q,count=22)
  expect(q.locator('#enterWorkshop')).to_be_disabled()
  expect(q.locator('#depth')).to_have_text('110 m')
  click(q,'Scan')
  if rig=='scout':expect(q.locator('#scanRoutes')).to_contain_text('Optional deep pocket')
  else:expect(q.locator('#scanRoutes')).not_to_contain_text('Optional deep pocket')
  drill(q,'Right ▶',6)
  if rig=='bore':
   click(q,'Scan');expect(q.locator('#scanRoutes')).to_contain_text('Optional deep pocket')
  drill(q,count=5)
  expect(q.locator('#depth')).to_have_text('135 m')
  lev[rig]=int(q.locator('#fuel').inner_text().split()[0])
  click(q,'Return to base')
  expect(q.locator('#log')).to_contain_text('Canyon Chroma paint')
  click(q,'Enter Rig Workshop')
  before=q.locator('#rigStats').inner_text()
  q.locator('#paintCollection summary').click(); q.locator('#paint-chroma').click()
  expect(q.locator('#shopRig')).to_have_attribute('data-paint','chroma')
  expect(q.locator('#rigStats')).to_have_text(before)
  click(q,'Cargo rack: upgrade for 140 RC')
  expect(q.locator('#rigStats')).to_contain_text(f'{slots+3} cargo slots')
  q.locator('#chooseRig-'+('bore' if rig=='scout' else 'scout')).click()
  expect(q.locator('#rigStats')).to_contain_text('7 cargo slots' if rig=='scout' else '8 cargo slots')
  expect(q.locator('#shopRig')).to_have_attribute('data-paint','chroma')
  expect(q.locator('#shop .item').filter(has_text='Cargo rack')).to_contain_text('Cargo rack · 2')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  q.reload();click(q,'Enter Rig Workshop')
  expect(q.locator('#shopRig')).to_have_attribute('data-paint','chroma')
  assert not errors,errors
  print(rig,'fuel at 135 m:',lev[rig],flush=True)
  q.close()
 assert lev['bore']>lev['scout']+8,lev
 b.close()
print('PASS: unlock, same canyon with meaningful tradeoffs, workshop carryover, earned cosmetic only, save/reload.')
