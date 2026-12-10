"""A touch can't drill continuously, even before a release event arrives."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
url=Path(sys.argv[1]).resolve().as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
    q=b.new_page(viewport={'width':390,'height':730},is_mobile=True,has_touch=True)
    q.add_init_script('Math.random=()=>.99')
    errors=[]
    q.on('pageerror',lambda e:errors.append(str(e)))
    q.goto(url)
    q.locator('#enterMine').tap()
    c=q.context.new_cdp_session(q)
    down=q.get_by_role('button',name='▼ Drill',exact=True)
    up=q.get_by_role('button',name='▲ Up',exact=True)
    depth=q.locator('#depth')
    def begin(button):
        button.scroll_into_view_if_needed()
        r=button.bounding_box()
        c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':r['x']+r['width']/2,'y':r['y']+r['height']/2}]})
    def end(kind='touchEnd'):
        c.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[]})
    begin(down)
    q.wait_for_timeout(850)
    expect(depth).to_have_text('5 m')
    end('touchCancel')
    q.wait_for_timeout(450)
    expect(depth).to_have_text('5 m')
    begin(down)
    end()
    begin(down)
    end()
    q.wait_for_timeout(500)
    expect(depth).to_have_text('15 m')
    begin(up)
    q.wait_for_timeout(700)
    expect(depth).to_have_text('10 m')
    end()
    q.wait_for_timeout(300)
    expect(depth).to_have_text('10 m')
    assert not errors,errors
    b.close()
print('PASS: held or canceled touch is one tile; rapid next taps and Up still work.')
