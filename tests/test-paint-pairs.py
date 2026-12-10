"""Ensure earned paint pairs share requirements, not statistics."""
import os,sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for earned,width in [(0,390),(1,1366),(2,390),(3,1366)]:
  page=b.new_page(viewport={'width':width,'height':815},has_touch=width<450)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  seed={'bank':700,'master':earned>=1,'completed':[1] if earned>=2 else [],'canyonBonus':earned>=3,'paint':'chroma' if earned==3 else 'wildcat','drill':1,'tank':1,'hold':1,'scanner':1}
  page.add_init_script("if(!sessionStorage.paintFixture){localStorage.setItem('fh-deep-v03',JSON.stringify("+json.dumps(seed)+"));sessionStorage.paintFixture='true';}")
  page.goto(Path(sys.argv[1]).resolve().as_uri())
  btn=lambda n:page.get_by_role('button',name=n,exact=True)
  btn('Enter Rig Workshop').click();page.locator('.paintCollection > summary').click()
  expect(page.locator('.paintCard')).to_have_count(8)
  expect(page.locator('#paintProgress')).to_contain_text(str(2+2*earned)+' / 8 earned')
  expect(page.locator('#shopRig')).to_have_attribute('data-paint',seed['paint'])
  base=page.evaluate('[fuel,cap(),surveyRange(),state.bank,state.drill,state.tank,state.hold,state.scanner]')
  for tier,(names,ids) in enumerate([( ('Survey Stripe','Rose Quartz'), ('stripe','rose') ),( ('Strata Silver','Amethyst Pearl'), ('silver','amethyst') ),( ('Canyon Chroma','Aurora Chroma'), ('chroma','aurora') )],1):
   pair=[page.locator('.paintCard').filter(has_text=name) for name in names]
   assert len({c.locator('.paintSample').evaluate('e=>getComputedStyle(e).backgroundImage') for c in pair})==2
   for name,id,card in zip(names,ids,pair):
    if earned<tier:
     expect(card.locator('.paintStatus')).to_have_text('Locked')
     expect(card.get_by_role('button')).to_have_count(0)
    else:
     button=page.locator('#paint-'+id)
     if width<450:button.tap()
     else:button.press('Enter')
     expect(page.locator('#shopRig')).to_have_attribute('data-paint',id)
     expect(card.locator('.paintStatus')).to_have_text('Equipped')
     assert page.evaluate('[fuel,cap(),surveyRange(),state.bank,state.drill,state.tank,state.hold,state.scanner]')==base
   if tier==3 and earned==3:
    expect(page.locator('#shopRig')).to_have_attribute('data-paint','aurora')
    assert page.locator('#shopRig .rigTrim').first.evaluate('e=>getComputedStyle(e).fill').endswith('#auroraStripe")')
  if earned>0:
   current=page.evaluate('state.paint')
   page.reload()
   assert page.evaluate('state.paint')==current
  assert not errors,errors
 b.close()
print('PASS: 8 paints, all tier gates, distinct swatches and Chroma finish, keyboard/touch, old selected paint compatibility, persistence and unchanged rig stats.')
