import sys;U=sys.argv[1];T=sys.argv[2]
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
  for vp,n in [({'width':1300,'height':900},'desk'),({'width':390,'height':844},'mob')]:
    pg=b.new_context(viewport=vp).new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(U+'#c=Balloon');pg.wait_for_timeout(2000)
    VIEWS=['compact','stacked','table'] if pg.is_visible('#view') else ['table']  # View dropdown hidden since v1.29 (FEATURES.altViews=false)
    for v in VIEWS:
      (pg.select_option('#view',v) if pg.is_visible('#view') else None);pg.wait_for_timeout(500);pg.screenshot(path=f'/workspace/coronary-specs/app/live-{T}-{v}-{n}.png')
    pg.click(".pk input[data-i=\"0\"]");pg.wait_for_timeout(300);dis=pg.locator('.pk .list .dis:visible').count()
    if dis: pg.locator('.pk .list .dis:visible').first.dispatch_event('mousedown');pg.wait_for_timeout(400)
    v=pg.eval_on_selector_all('.pk input','e=>e.map(x=>x.value)');f=[x for x in v if x]
    print(n,'disabled',dis,'dupes',len(f)-len(set(f)))
  print('errors',errs)
