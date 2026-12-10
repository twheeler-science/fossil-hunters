from pathlib import Path
from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 page=b.new_page(viewport={'width':1366,'height':768})
 page.set_default_timeout(5000)
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.add_init_script('Math.random=()=>0.5')
 page.goto(Path('fossil-museum-qa/index.html').resolve().as_uri())
 def button(n): return page.get_by_role('button',name=n,exact=True)
 def drill(n):
  for _ in range(n):
   button('▼ Drill').click()
   if page.locator('.discoveryDialog').is_visible():button('Continue').click()
 def choose(labels):
  for label in labels: button(label).click()
 expect(page.locator('#depth')).to_have_text('0 m')
 drill(23)
 expect(page.locator('#depth')).to_have_text('115 m')
 button('Return to base').click()
 button('Research lab').click()
 choose(['C','Continue','C lies below A and B','Continue','No, it establishes relative order','Continue','Begin independent check','J','P is older than Q','Return to workshop','Back to base'])
 page.locator('#expedition').select_option('1')
 drill(4)
 button('Return to base').click()
 button('Rock-Layer Mystery').click()
 choose(['Striped sandstone with shell X','E3','Both layers are dark limestone and contain crinoid fragments.','Return to mission board'])
 page.locator('#expedition').select_option('2')
 drill(4)
 button('Return to base').click()
 button('Field check').click()
 choose(['30 million years','20 million years','Return to mission board'])
 expect(page.locator('#mission')).to_contain_text('Expedition complete')
 page.reload()
 expect(page.locator('#mission')).to_contain_text('Expedition complete')
 assert not errors,errors
 print('Passed Chromium desktop UI playthrough: 3 expeditions, fossil returns, research unlocks, both field checks, reload persistence.')
 b.close()
