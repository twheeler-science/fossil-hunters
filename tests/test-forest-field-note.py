from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for width in (1366,390):
  page=b.new_page(viewport={'width':width,'height':820},has_touch=width<500)
  page.add_init_script("""localStorage.setItem('fh-deep-v03',JSON.stringify({bank:0,master:true,museum:{8:1}}));""")
  page.route('https://**/*',lambda route:route.abort())
  page.goto(Path(sys.argv[1]).resolve().as_uri())
  page.get_by_role('button',name='Enter Fossil Museum').click()
  note=page.locator('#forestFieldNote')
  expect(note).to_be_hidden()
  page.get_by_role('button',name='View Petrified Forest wing').click()
  expect(note.locator('summary')).to_be_visible()
  expect(note.locator('p').first).to_be_hidden()
  if width<500:note.locator('summary').tap()
  else:note.locator('summary').press('Enter')
  expect(note.get_by_text('Our dig site is fictional.',exact=False)).to_be_visible()
  expect(note.get_by_role('link')).to_have_attribute('href','https://www.nps.gov/pefo/learn/nature/ginkgo-biloba.htm')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  page.get_by_role('button',name='View main collection').click()
  expect(note).to_be_hidden()
  page.get_by_role('button',name='View Petrified Forest wing').click()
  expect(note.locator('p').first).to_be_hidden()
 b.close()
print('PASS: optional forest-only NPS field note, keyboard/touch, no overflow and no network dependency.')
