"""Welcome page, private portrait, music opt-in and non-destructive entry."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),args=['--no-sandbox','--autoplay-policy=user-gesture-required'])
    for mobile in (False,True):
        q=b.new_page(viewport={'width':390 if mobile else 1366,'height':690 if mobile else 800},has_touch=mobile)
        errors=[]
        q.on('pageerror',lambda e:errors.append(str(e)))
        q.add_init_script('Math.random=()=>.99')
        if mobile:
            q.add_init_script("""if(!localStorage.getItem('fh-deep-v03'))localStorage.setItem('fh-deep-v03',JSON.stringify({bank:345,runs:2,museum:{0:1}}));localStorage.setItem('fh-music','off')""")
        q.goto(Path(sys.argv[1]).resolve().as_uri())
        expect(q.get_by_role('heading',name='Fossil Hunters',exact=True)).to_be_visible()
        expect(q.locator('#gameMain')).to_be_hidden()
        expect(q.get_by_role('img',name='Mr. Wheeler wearing his brown explorer hat')).to_be_visible()
        assert q.evaluate("document.querySelector('#welcomeNote img').naturalWidth>0 && document.querySelectorAll('#mentor img').length===1")
        assert q.evaluate('musicCtx===null && y===0')
        q.keyboard.press('ArrowDown')
        assert q.evaluate('musicCtx===null && y===0')
        if mobile:
            assert q.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            q.screenshot(path='fh-welcome-build/mobile.png')
            q.locator('#enterMine').tap()
            assert q.evaluate('musicCtx===null && state.bank===345 && state.museum[0]===1')
        else:
            q.screenshot(path='fh-welcome-build/desktop.png')
            q.get_by_role('button',name='Play intro music').click()
            q.wait_for_function("musicCtx?.state==='running' && musicTheme==='intro' && musicNotes.size>0")
            q.get_by_role('button',name='Pause intro music').click()
            q.wait_for_function("lastMusicGain===0")
            q.get_by_role('button',name='Start Drilling').focus()
            q.keyboard.press('Enter')
            q.wait_for_function("musicTheme==='mine' && musicCtx?.state==='running'")
        expect(q.locator('#welcomeScreen')).to_be_hidden()
        expect(q.locator('#gameMain')).to_be_visible()
        expect(q.locator('#world')).to_be_focused()
        expect(q.locator('#depth')).to_have_text('0 m')
        drill=q.get_by_role('button',name='▼ Drill',exact=True)
        (drill.tap if mobile else drill.click)()
        expect(q.locator('#depth')).to_have_text('5 m')
        assert not errors,errors
        q.close()
    b.close()
print('PASS: welcome, approved portrait, silent load, intro playback/pause, first dig, saved progress and mute at 390/1366 px')
