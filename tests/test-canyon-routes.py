"""Canyon barrier stops real moves and scanner estimates route around it."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox'])
    for width in [1280,390]:
        q=b.new_page(viewport={'width':width,'height':750},has_touch=width==390)
        q.add_init_script("""Math.random=()=>.99;localStorage.setItem('fh-deep-v03', JSON.stringify({bank:500,master:true,expedition:1,rig:"scout",tank:1}));""")
        errors=[]
        q.on('pageerror',lambda e:errors.append(str(e)))
        q.goto(Path(sys.argv[1]).resolve().as_uri())
        def tap(loc): (loc.tap if width==390 else loc.click)()
        tap(q.locator('#enterMine'))
        def button(label):return q.get_by_role('button',name=label,exact=True)
        def move(d,n=1):
            for _ in range(n):
                tap(button(d))
                if button('Continue').is_visible():tap(button('Continue'))
        def fuel():return float(q.locator('#fuel').inner_text().split()[0])
        expect(q.locator('#canyonRoutes')).to_contain_text('30 to 105 m')
        if width==390:
            move('◀ Left',3);move('▼ Drill',7)
            expect(q.locator('#depth')).to_have_text('35 m')
            assert q.evaluate('cargo.length===1 && cargo[0].id===0')
            assert fuel()>126
            tap(button('Return to base'))
            expect(q.locator('#log')).to_contain_text('Returned safely')
            expect(button('Rock-Layer Mystery')).to_be_enabled()
        else:
            # Attempt to cross the actual barrier at 60 m.
            move('▼ Drill',12);move('Right ▶',2)
            before=fuel()
            move('Right ▶')
            assert q.evaluate('x===12 && y===12')
            assert fuel()==before
            expect(q.locator('#log')).to_contain_text('cannot drill through')
            # A target across the ridge at the same depth must be reached via its end.
            route=q.evaluate('surveyRoute(16,12)')
            assert not route['blocked'] and len(route['steps'])==3,route
            # Use the deep crossing, then actual Scan for the optional pocket.
            move('▼ Drill',10)
            expect(q.locator('#depth')).to_have_text('110 m')
            tap(button('Scan'))
            expect(q.locator('#scanRoutes')).to_contain_text('Optional deep pocket')
            move('Right ▶',4);move('▼ Drill',5)
            expect(q.locator('#depth')).to_have_text('135 m')
            assert q.evaluate('cargo.some(f=>f.deepSurvey)')
            tap(button('Return to base'))
            expect(q.locator('#log')).to_contain_text('Optional deep survey: +120 RC')
            assert q.evaluate('state.canyonBonus')
        assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
        assert not errors,errors
        q.close()
    b.close()
print('PASS: real barrier/no fuel spent, scanner detour, shallow return/field check and optional deep return.')
