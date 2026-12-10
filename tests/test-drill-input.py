"""Quick presses must move exactly one tile; a deliberate hold repeats."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
    for mobile in (False,True):
        q=b.new_page(viewport={'width':390 if mobile else 1366,'height':720},has_touch=mobile)
        q.add_init_script('Math.random=()=>.99;')
        q.goto(Path(sys.argv[1]).resolve().as_uri())
        (q.locator('#enterMine').tap if mobile else q.locator('#enterMine').click)()
        errors=[]
        q.on('pageerror',lambda err:errors.append(str(err)))
        def btn(name):return q.get_by_role('button',name=name,exact=True)
        def depth(m):expect(q.locator('#depth')).to_have_text(f'{m} m',timeout=2500)
        def tap(name):
            (btn(name).tap if mobile else btn(name).click)()
            if name=='▼ Drill' and btn('Continue').is_visible():
                (btn('Continue').tap if mobile else btn('Continue').click)()
        tap('▲ Up')
        depth(0)
        expect(q.locator('#log')).to_contain_text('Already at the surface')
        for m in (5,10,15):
            tap('▼ Drill');depth(m)
        if mobile:
            tap('▲ Up');depth(10)
            tap('▲ Up');depth(5)
            tap('▲ Up');depth(0)
        else:
            # All key-down/up pairs occur without a frame between them.
            for key,m in [('ArrowUp',10),('w',5),('ArrowUp',0),('ArrowDown',5),('s',10)]:
                q.locator('#world').focus();q.keyboard.press(key);depth(m)
            btn('▲ Up').focus();q.keyboard.press('Enter');depth(5)
            tap('▼ Drill');depth(10)
            tap('▼ Drill');depth(15)
            tap('▼ Drill');depth(20)
            q.keyboard.down('ArrowUp');expect(q.locator('#depth')).to_have_text('10 m',timeout=450);q.keyboard.up('ArrowUp');depth(10)
            q.wait_for_timeout(280);depth(10)
            u=btn('▲ Up');u.scroll_into_view_if_needed()
            r=u.bounding_box();q.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2)
            q.mouse.down();expect(q.locator('#depth')).to_have_text('0 m',timeout=450);q.mouse.up();depth(0)
        assert not errors,errors
        q.close()
    b.close()
print('PASS: quick Up/W, mouse, touch, keyboard activation, held movement, release and surface feedback')
