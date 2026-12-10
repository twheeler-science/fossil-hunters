"""Verify the return report without changing the extraction economy."""
from pathlib import Path
import os, sys
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],
                                args=['--no-sandbox'])
    for width in (390, 1280):
        page = browser.new_page(viewport={'width':width,'height':720}, has_touch=width==390)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script('Math.random=()=>.99')
        page.goto(Path(sys.argv[1]).resolve().as_uri())

        def control(name):
            return page.get_by_role('button', name=name, exact=True)

        def drill():
            control('▼ Drill').click()
            if control('Continue').is_visible():
                control('Continue').click()

        for _ in range(4):
            drill()
        control('Return to base').click()
        expect(page.locator('#overlay')).to_be_hidden()
        expect(page.locator('#log')).to_contain_text('Returned safely')
        assert page.evaluate('state.safeRuns') == 1

        drill()
        page.evaluate('fuel=0;refresh()')
        bank = page.evaluate('state.bank')
        control('Return to base').click()
        modal = page.get_by_role('dialog',name='Emergency extraction')
        expect(modal).to_contain_text('At 5 m, you had 0 fuel left')
        expect(modal).to_contain_text('You had no fossils in cargo')
        expect(modal).to_contain_text('+0 RC')
        assert page.evaluate('state.bank') == bank
        page.keyboard.press('Escape')
        expect(modal).to_be_hidden()
        expect(control('Return to base')).to_be_focused()

        for _ in range(12):
            drill()
        old = page.evaluate('({bank:state.bank,count:cargo.length,pay:cargo.reduce((n,f)=>n+catalog[f.id][4],0),museum:Object.values(state.museum).reduce((a,b)=>a+b,0)})')
        assert old['count'] > 0
        page.evaluate('fuel=0;refresh()')
        control('Return to base').click()
        expect(modal.get_by_role('heading')).to_be_focused()
        expect(modal).to_contain_text(f"All {old['count']} made it to the museum")
        earn = old['pay']//2
        expect(modal).to_contain_text(f'+{earn} RC')
        expect(modal).to_contain_text(f'{old["pay"]-earn} RC.')
        assert page.evaluate('state.bank') == old['bank']+earn
        assert page.evaluate('Object.values(state.museum).reduce((a,b)=>a+b,0)') == old['museum']+old['count']
        control('Continue at base').click()
        expect(modal).to_be_hidden()
        page.reload()
        expect(modal).to_be_hidden()
        assert page.evaluate('state.bank') == old['bank']+earn
        # At 115 m the actual return threshold is 12.65 fuel.
        for remaining, rescue in ((12.60, True), (12.70, False)):
            page.evaluate(f'y=23;fuel={remaining};refresh()')
            expect(page.locator('#fuel')).to_have_text(f'{remaining:g} / 100')
            expect(page.locator('#reserve')).to_contain_text('12.65')
            control('Return to base').click()
            if rescue:
                expect(modal).to_contain_text('A safe return needed 12.65')
                expect(modal).to_contain_text('You were 0.05 fuel short')
                control('Continue at base').click()
            else:
                expect(modal).to_be_hidden()
                expect(page.locator('#log')).to_contain_text('Returned safely')
        assert not errors, errors
        page.close()
    browser.close()
print('PASS: safe return, empty and loaded extraction, credits, focus, and reload at desktop and phone widths.')
