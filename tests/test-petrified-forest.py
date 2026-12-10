"""Regression: explore the forest with real drill controls; no live saves."""
import os,sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect

names=['Petrified wood','Ginkgo leaf impression','Petrified conifer cone']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for width in (1366,390):
  page=b.new_page(viewport={'width':width,'height':840},has_touch=width<500)
  err=[];page.on('pageerror',lambda e:err.append(str(e)))
  page.route('https://**/*',lambda r:r.abort())
  page.add_init_script("""Math.random=()=>.65;
  if(!sessionStorage.forestTestInit){
    localStorage.setItem('fh-deep-v03',JSON.stringify({bank:500,layers:[0,1,2],master:false,museum:{0:1,2:1},rig:'starter',paint:'wildcat'}));
    sessionStorage.forestTestInit='true';
  }""")
  page.goto(Path(sys.argv[1]).resolve().as_uri())
  btn=lambda n:page.get_by_role('button',name=n,exact=True)
  box=page.get_by_role('dialog')
  def act(button): button.tap() if width<500 else button.press('Enter')
  def step(label,n=1):
   for _ in range(n):act(btn(label))
  def photo(name):
   expect(box.get_by_role('heading',name=name,exact=True)).to_be_visible()
   assert box.get_by_role('img').evaluate('e=>e.decode().then(()=>e.naturalWidth)')>200
   expect(box.get_by_text('Real specimen example',exact=False)).to_be_visible()
   act(box.get_by_role('button',name='Continue',exact=True))
   expect(box).to_be_hidden()
  sel=page.locator('#expedition')
  expect(sel).to_have_value('0')
  expect(sel.locator('option[value="3"]')).to_be_disabled()
  assert page.evaluate('grid.every(row=>row.every(t=>t.f===undefined||t.f<8))')
  # Earn the unlock through the existing research UI.
  btn('Research lab').click()
  for label in ['C','Continue','C lies below A and B','Continue','No, it establishes relative order','Continue','Begin independent check','J','P is older than Q','Return to workshop','Back to base']:
   btn(label).click()
  expect(sel.locator('option[value="3"]')).to_be_enabled()
  expect(sel.locator('option[value="2"]')).to_be_disabled()
  sel.select_option('3')
  expect(page.locator('#hudLayer')).to_have_text('Forest surface')
  page.locator('#scan').click();expect(page.locator('#scanRoutes')).to_contain_text('3 right')
  assert page.evaluate("grid.every(row=>row.every(t=>t.f<0||t.f>=8))")
  step('Right ▶',3);photo(names[0]);expect(page.locator('#depth')).to_have_text('0 m')
  expect(sel).to_be_disabled();step('Return to base')
  expect(sel).to_be_enabled();expect(page.locator('#mission')).to_contain_text('Field check ready')
  btn('Field check').click();btn('The specimen was once part of a tree.').click();btn('Return to mission board').click()
  expect(page.locator('#mission')).to_contain_text('Expedition complete')
  step('◀ Left',3);step('▼ Drill',3);photo(names[1]);expect(page.locator('#depth')).to_have_text('15 m')
  step('◀ Left',4);page.locator('#scan').click();expect(page.locator('#scanRoutes')).to_contain_text('Rare cone signal')
  step('▼ Drill',5);photo(names[2]);expect(page.locator('#depth')).to_have_text('40 m')
  step('Return to base');expect(page.locator('#log')).to_contain_text('Rare cone survey: +100 RC')
  assert page.evaluate("state.forestBonus&&state.museum[8]===1&&state.museum[9]===1&&state.museum[10]===1")
  # Updating the map changes the shallow routes. No repeat reward.
  page.evaluate('Math.random=()=>.35')
  btn('New survey site').click()
  assert page.evaluate('!grid[0][7].open && grid[0][13].open && grid[8][16].f===10')
  page.evaluate("Object.assign(grid[y+1][x],{open:false,f:10})")
  step('▼ Drill');expect(box).to_be_hidden();step('Return to base')
  assert '+100 RC' not in page.locator('#log').inner_text()
  btn('Enter Fossil Museum').click()
  expect(page.locator('#galleryFloor button')).to_have_count(8)
  btn('View Petrified Forest wing').click()
  expect(page.locator('#galleryMilestone')).to_contain_text('3 / 3')
  btn('Case 3: Petrified conifer cone').click()
  expect(page.locator('#exhibitText')).to_contain_text('from the Petrified Forest')
  btn('View main collection').click()
  expect(btn('Case 1: Fern impression')).to_be_visible()
  expect(btn('Case 3: Ammonite')).to_be_visible()
  btn('Back to base').click();page.reload()
  expect(sel).to_have_value('3')
  expect(page.locator('#canyonOptional')).to_contain_text('Rare cone survey complete')
  sel.select_option('0')
  expect(page.locator('#hudLayer')).to_have_text('Base camp')
  assert not err,err
 b.close()
print('PASS: desktop/touch, original mission unlock, randomized forest, surface travel, rare cone scan and one-time payout, photos, dedicated museum wing, persistence.')
