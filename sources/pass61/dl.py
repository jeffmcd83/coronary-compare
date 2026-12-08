import json,subprocess,os,time
L=json.load(open('k_list.json'))
for k,pc,d,a,n,h in L:
    if h: continue
    f=f'raw/ksum/{k}.pdf'
    if os.path.exists(f) and os.path.getsize(f)>20000: continue
    y=k[1:3]
    for url in [f'https://www.accessdata.fda.gov/cdrh_docs/pdf{y}/{k}.pdf',f'https://www.accessdata.fda.gov/cdrh_docs/pdf{int(y)}/{k}.pdf' if y.startswith('0') else None]:
        if not url: continue
        c=subprocess.run(['curl','-s','-o',f,'-w','%{http_code}','-A','Mozilla/5.0',url],capture_output=True,text=True).stdout
        if c=='200' and os.path.getsize(f)>20000:
            subprocess.run(['pdftotext','-layout',f,f[:-4]+'.txt']);break
    print(k,c,flush=True);time.sleep(1.5)
