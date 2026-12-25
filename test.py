import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import tempfile
with sync_playwright() as p, tempfile.TemporaryDirectory() as td:
 b=p.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox'])
 t=b.new_page();t.set_default_timeout(2500)
 t.on("pageerror",lambda e:print(e))
 t.on("dialog",lambda d:d.accept())
 t.goto(Path('史局.html').resolve().as_uri())
 click=lambda s:t.get_by_text(s,exact=True).first.click()
 fill=lambda k,v:t.fill('[name='+k+']',v)
 assert t.locator('aside button').count()==10
 click('先推演');t.fill('#guess','另择封地');click('记录并揭晓');assert t.is_visible('#answer')
 click('结束推演');click('牌谱索引');assert t.locator('#f .tag').count()==144
 click('关闭');click('＋ 新案');fill('name','案例');fill('source','出处');click('保存')
 click('＋ 录一回合');fill('actor','甲');fill('title','乙');t.click('[data-n="53"]');click('保存')
 t.reload();assert t.locator('option').count()==2
 t.fill('#q','重释');assert t.locator('aside button:has-text("甲")').count()==1
 with t.expect_download() as d:click('导出全库')
 path=Path(td)/'data.json';d.value.save_as(path)
 t.set_input_files('#file',path);t.wait_for_function("db.length===4")
 assert t.evaluate('db[3].rows[0].cards[0]')==53
 print('OK')
 b.close()
