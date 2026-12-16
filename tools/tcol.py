import sys;U=sys.argv[1];T=sys.argv[2]
from playwright.sync_api import sync_playwright
A='/workspace/coronary-specs/app/'
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
  for vp,n in [({'width':1300,'height':900},'desk'),({'width':390,'height':844},'mob')]:
    pg=b.new_context(viewport=vp).new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(U+'#c=DES');pg.wait_for_timeout(2500)
    cats=pg.eval_on_selector_all('#cat option','o=>o.map(x=>x.value)')
    for c in cats:
      pg.select_option('#cat',c);pg.wait_for_timeout(250)
      hd=pg.eval_on_selector_all('th.hp .vend','e=>e.map(x=>x.childNodes[0].textContent.trim()+"("+x.querySelector(".cnt").textContent.split(" ")[0]+")")')
      if n=='desk':print(c,'|',', '.join(hd))
    pg.select_option('#cat','DES');pg.wait_for_timeout(300)
    VIEWS=['compact','stacked','table'] if pg.is_visible('#view') else ['table']  # View dropdown hidden since v1.29 (FEATURES.altViews=false)
    for v in VIEWS:
      (pg.select_option('#view',v) if pg.is_visible('#view') else None);pg.wait_for_timeout(300);pg.screenshot(path=A+f'{T}-cols-{v}-{n}.png')
      pg.evaluate("document.querySelector('main').scrollLeft=9999");pg.wait_for_timeout(200);pg.screenshot(path=A+f'{T}-cols-scrolled-{v}-{n}.png');pg.evaluate("document.querySelector('main').scrollLeft=0")
    (pg.select_option('#view','compact') if pg.is_visible('#view') else None);pg.select_option('#cat','Balloon');pg.wait_for_timeout(300);pg.screenshot(path=A+f'{T}-balloon-teleflex-note-{n}.png')
    pg.fill('#gq','biofreedom');pg.wait_for_timeout(400);pg.locator('#gl [data-k]').first.dispatch_event('mousedown');pg.wait_for_timeout(500)
    print(n,'search->',pg.input_value('#cat'),[x for x in pg.eval_on_selector_all('.pk input','e=>e.map(x=>x.value)')])
    pg.locator('.fam').first.click();pg.wait_for_timeout(300);print(n,'family',pg.is_visible('#fd'));pg.keyboard.press('Escape')
    pg.check('#diff');pg.wait_for_timeout(200);pg.uncheck('#diff');pg.locator('tr.sh').first.click();print(n,'collapsed',pg.locator('tbody.col').count())
  print('errors',errs)
