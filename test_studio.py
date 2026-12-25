import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as runner:
    b=runner.chromium.launch(executable_path=os.getenv('CHROME'))
    t=b.new_page()
    t.set_default_timeout(2000)
    errors=[]
    t.on('pageerror',lambda e:errors.append(str(e)))
    t.goto(Path('编剧工作台.html').resolve().as_uri())
    t.click('#demo')
    assert '080 代行' in t.input_value('#out')
    t.fill('#find','排他')
    t.click('#pool button:first-child')
    t.reload()
    assert 'L05 排他' in t.input_value('#out')
    for n in ['达成','保全','求解','关系','安顿','历程']:
        t.get_by_text(n,exact=True).first.click()
        for j in range(t.locator('#method option').count()-1):
            t.select_option('#method',str(j))
            assert 'undefined' not in t.input_value('#out')
    with t.expect_download() as d:t.click('#save')
    assert '历程' in d.value.path().read_text()
    assert not errors,errors
    b.close()
    print('PASS')
