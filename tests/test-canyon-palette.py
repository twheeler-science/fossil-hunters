"""Retro trailhead treatment remains local to Canyon and keeps gameplay colors intact."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
 for width in (1280,390):
  q=b.new_page(viewport={'width':width,'height':770},has_touch=width==390)
  q.add_init_script('Math.random=()=>.99;localStorage.setItem("fh-deep-v03",JSON.stringify({bank:100,master:true,expedition:1,paint:"wildcat"}));')
  q.goto(Path(sys.argv[1]).resolve().as_uri())
  q.locator('#enterMine').click()
  def color(code):
   rgb=[int(code[i:i+2],16) for i in (0,2,4)]
   return f"""(()=>{{const s=ctx.getImageData(0,0,cv.width,cv.height).data;let n=0;for(let i=0;i<s.length;i+=4){{if(s[i]=={rgb[0]}&&s[i+1]=={rgb[1]}&&s[i+2]=={rgb[2]})n++;}}return n}})()"""
  expect(q.locator('#westTrail')).to_have_css('border-left-color','rgb(66, 244, 213)')
  expect(q.locator('#eastTrail')).to_have_css('border-left-color','rgb(255, 119, 109)')
  assert q.evaluate('activePaint().color==="#70da79" && activePaint().shade==="#285ca7"')
  for btn,col1,col2,tag in [('#westTrail','42f4d5','ffe06e','west'),('#eastTrail','c980ff','ff776d','east')]:
   q.locator(btn).click()
   for _ in range(3):q.get_by_role('button',name='▼ Drill',exact=True).click()
   expect(q.locator('#depth')).to_have_text('15 m')
   q.wait_for_function(color(col1)+'>100 && '+color(col2)+'>30')
   q.locator('#world').screenshot(path=f'fh-retro-canyon-build/{tag}-{width}.png')
   q.get_by_role('button',name='Return to base',exact=True).click()
  q.locator('#expedition').select_option('0')
  expect(q.locator('#trailheads')).to_be_hidden()
  q.wait_for_function(color('42f4d5')+'===0 && '+color('c980ff')+'===0')
  assert q.evaluate('activePaint().color==="#70da79" && activePaint().shade==="#285ca7"')
  q.close()
 b.close()
print('PASS: both retro palettes rendered in Canyon, none in First Descent, and Wildcat paint unchanged.')
