"""Regression for clean, current and old saves in the packaged candidate."""
from pathlib import Path
import json, os, sys
from playwright.sync_api import expect, sync_playwright

package = Path(sys.argv[1]).resolve().read_bytes()
url = 'http://localhost:8724/fossil-hunters/'
v2 = dict(bank=300, best=45, runs=2, tank=1, layers=[0], museum={0:1})
v3 = dict(bank=750, best=135, drill=1, scanner=2, master=True,
          layers=[0,1,2], museum={0:2,1:1}, completed=[1], expedition=2,
          evidence=[dict(expedition=1, id=2, stratum=1)])
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/tmp/chromium'),
                               args=['--no-sandbox','--disable-dev-shm-usage'])
    for case in ('clean','old','current'):
        page = browser.new_page()
        page.route(url,lambda route: route.fulfill(body=package,content_type='text/html; charset=utf-8'))
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        if case != 'clean':
            storage = {'fh-deep-v02':json.dumps(v2)}
            if case == 'current':
                storage['fh-deep-v03'] = json.dumps(v3)
            page.add_init_script('''if(!localStorage.getItem('fixture-seeded')){
                for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v);
                localStorage.setItem('fixture-seeded','1');}''' % json.dumps(storage))
        page.goto(url)
        expected = {'clean':0,'old':300,'current':750}[case]
        expect(page.locator('#bank')).to_have_text(f'{expected} RC')
        assert page.evaluate("localStorage.getItem('fh-v03-migrated')") == '1'
        assert page.evaluate("state.paint==='factory' && state.rig==='starter'")
        if case == 'current':
            assert page.evaluate("state.scanner===2 && state.museum[0]===2 && state.completed.includes(1) && state.expedition===2 && state.evidence.length===1")
        if case == 'old':
            expect(page.locator('#best')).to_have_text('45 m')
            assert page.evaluate("state.tank===1 && state.museum[0]===1")
            page.reload()
            expect(page.locator('#bank')).to_have_text('300 RC')
            page.get_by_role('button',name='Continue Expedition',exact=True).click()
            page.get_by_role('button',name='Reset save',exact=True).click()
            assert page.evaluate("localStorage.getItem('fh-v03-migrated')")=='1'
            with page.expect_navigation(wait_until='load'):
                page.get_by_role('dialog').get_by_role('button',name='Reset',exact=True).click()
            expect(page.locator('#bank')).to_have_text('0 RC')
            assert page.evaluate("JSON.parse(localStorage.getItem('fh-deep-v02')).bank") == 300
        assert not errors,errors
        page.close()
    browser.close()
print('PASS: clean, v0.3 precedence/preserved progress, and one-time v0.2 import/reset.')
