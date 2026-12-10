"""Browser regression for the earned-credits-only Specimen Exchange."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if 'CHROMIUM_PATH' in os.environ else {}),args=['--no-sandbox','--disable-dev-shm-usage'])
    t=b.new_page(viewport={'width':390,'height':800})
    t.set_default_timeout(8000)
    errors=[]
    t.on('pageerror',lambda e:errors.append(str(e)))
    t.add_init_script("""Math.random=()=>.99;
      if (!localStorage.getItem('fh-deep-v03')) localStorage.setItem('fh-deep-v03',JSON.stringify({bank:1000,museum:{0:2,2:1},layers:[0],master:false}));
    """)
    t.goto(Path(sys.argv[1]).resolve().as_uri())
    btn=lambda name:t.get_by_role('button',name=name,exact=True)
    btn('Enter Fossil Museum').click()
    t.locator('#tradeSelect').select_option('0')
    btn('Sell duplicate').click()
    expect(t.locator('#exchangeStatus')).to_contain_text('Earned 26 RC')
    assert t.evaluate('state.bank===1026 && fieldCount(0)===1')
    expect(btn('Sell duplicate')).to_be_disabled()
    btn('Open specimen pack · 140 RC').click()
    expect(t.get_by_role('dialog').get_by_text('No real money.',exact=False)).to_be_visible()
    btn('Cancel').click()
    assert t.evaluate('state.bank===1026')
    for i in range(4):
        btn('Open specimen pack · 140 RC').click()
        btn('Spend 140 RC').click()
        expect(t.locator('#exchangeStatus')).to_contain_text('Brachiopod')
    expect(t.locator('#rangeNote')).to_contain_text('guaranteed Rare')
    assert t.evaluate('state.regularPacks===4 && state.layers.length===1 && fieldCount(5)===0')
    t.reload()
    btn('Enter Fossil Museum').click()
    expect(t.locator('#rangeNote')).to_contain_text('guaranteed Rare')
    btn('Open specimen pack · 140 RC').click()
    btn('Spend 140 RC').click()
    expect(t.locator('#exchangeStatus')).to_contain_text('Guaranteed Rare: Stromatolite')
    expect(t.locator('#exhibitText')).to_contain_text('no field location')
    assert t.evaluate('state.bank===326 && state.regularPacks===0 && exchangeCount(7)===1 && fieldCount(7)===0 && state.layers.join(",")==="0" && !state.master')
    t.locator('#tradeSelect').select_option('5')
    btn('Sell duplicate').click()
    assert t.evaluate('exchangeCount(5)===3 && fieldCount(5)===0')
    assert t.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
    assert not errors,errors
    b.close()
print('PASS: duplicate protection, RC cost, cancellation, visible odds, rare guarantee after reload, separate field evidence, narrow viewport.')
