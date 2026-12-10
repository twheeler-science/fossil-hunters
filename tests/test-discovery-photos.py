"""Exercise excavation and the photo card on desktop and narrow phones."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright, expect
names=['Fern impression','Plant stem','Ammonite','Belemnite','Trilobite','Brachiopod','Crinoid fragment','Stromatolite']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for width,height in [(1366,768),(390,650)]:
  page=b.new_page(viewport={'width':width,'height':height},has_touch=width<500)
  page.route('https://**/*',lambda r:r.abort())
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  srcs=[]
  for i,name in enumerate(names):
   page.goto(Path(sys.argv[1]).resolve().as_uri())
   page.evaluate('(id)=>{Object.assign(grid[y+1][x],{open:false,f:id})}',i)
   drill=page.get_by_role('button',name='▼ Drill',exact=True)
   (drill.tap if width<500 else drill.click)()
   box=page.locator('#dialog')
   expect(box.get_by_role('heading',name=name,exact=True)).to_be_visible()
   img=box.get_by_role('img')
   expect(img).to_be_visible()
   assert img.evaluate('img=>img.decode().then(()=>img.naturalWidth)')>200
   assert img.get_attribute('alt').strip()
   srcs.append(img.get_attribute('src'))
   expect(box.get_by_text('Real specimen example',exact=False)).to_be_visible()
   expect(box.get_by_text('Game rarity:',exact=False)).to_be_visible()
   assert box.get_by_role('link',name='Photo:',exact=False).get_attribute('href').startswith('https://commons.wikimedia.org/wiki/File:')
   cont=box.get_by_role('button',name='Continue',exact=True)
   expect(cont).to_be_focused()
   assert cont.evaluate('e=>{const r=e.getBoundingClientRect();return r.top>=0 && r.bottom<=innerHeight}')
   if i in (2,4):box.screenshot(path=f'fh-fossil-photos/check-{width}-{i}.png')
   if width<500:cont.tap()
   else:cont.press('Enter')
   expect(box).to_be_hidden()
   expect(page.locator('#world')).to_be_focused()
   expect(page.locator('#depth')).to_have_text('5 m')
   # A second find of the same type in the same layer stays non-blocking.
   page.evaluate('(id)=>{Object.assign(grid[y+1][x],{open:false,f:id})}',i)
   drill.click()
   expect(box).to_be_hidden()
   expect(page.locator('#cargoNotice')).to_contain_text('Added to cargo')
  assert len(set(srcs))==8
  assert not errors,errors
 print('PASS: 16 excavations, 8 unique photos, offline decoding, alt/credit, rarity, desktop/mobile fit, keyboard/touch continuation, duplicate quick notices')
