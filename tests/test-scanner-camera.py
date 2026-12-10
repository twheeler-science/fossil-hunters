"""Exercise workshop purchases and camera framing in the teacher build."""
from pathlib import Path
import os, sys
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox','--disable-dev-shm-usage'])
    t=b.new_page(viewport={'width':1366,'height':768})
    errors=[]
    t.on('pageerror',lambda error: errors.append(str(error)))
    t.add_init_script("""Math.random=()=>.99;
        if(!localStorage.getItem('fh-deep-v03')) localStorage.setItem('fh-deep-v03',JSON.stringify({bank:5000,master:true}));""")
    url=Path(sys.argv[1]).resolve().as_uri()
    t.goto(url)
    btn=lambda name:t.get_by_role('button',name=name,exact=True)
    scanner=t.locator('#shop .item').filter(has_text='Scanner')
    views=[]
    for level in range(5):
        btn('Enter Rig Workshop').click()
        expect(scanner).to_contain_text('Scanner · '+str(level+1))
        btn('Back to base').click()
        btn('▼ Drill').click()
        expect(t.locator('#depth')).to_have_text('5 m')
        views.append(t.evaluate('cameraFor(x,y,state.scanner)'))
        expect(btn('Enter Rig Workshop')).to_be_disabled()
        assert t.evaluate("""[0,9,50,99].every(r=>[0,10,19].every(c=>{
            const {left,top,w,h}=cameraFor(c,r,state.scanner);
            return c*T>=left && (c+1)*T<=left+w+.001 && r*T>=top && (r+1)*T<=top+h+.001;
        }))""")
        if len(sys.argv)>2 and level in (0,4):
            t.locator('#world').screenshot(path=f'{sys.argv[2]}/scanner-{level+1}.png')
        btn('Return to base').click()
        if level<4:
            btn('Enter Rig Workshop').click()
            scanner.locator('button').click()
            assert t.evaluate('state.scanner')==level+1
            btn('Back to base').click()
    assert [v['zoom'] for v in views]==[2.5,2,1.6,1.25,1]
    assert all(a['w']<b['w'] and a['h']<b['h'] for a,b in zip(views,views[1:]))
    btn('Enter Rig Workshop').click()
    expect(scanner.locator('button')).to_have_text('Max')
    expect(scanner.locator('button')).to_be_disabled()
    t.set_viewport_size({'width':390,'height':844})
    t.reload()
    btn('Enter Rig Workshop').click()
    expect(scanner).to_contain_text('Scanner · 5')
    assert t.evaluate('cameraFor(x,y,state.scanner).zoom')==1
    assert t.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    assert not errors,errors
print('PASS: five scanner views widen, rover tiles remain visible, purchases max out and persist, mobile layout fits.')
