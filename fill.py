import csv,json
rows=list(csv.DictReader(open('coronary-specs-verified.csv')));SPEC=json.load(open('spec_by_cat.json'))
src=open('app/build.py').read();SIZE=eval(src.split('SIZE=')[1].split('\nSECT')[0])
import glob
NA=set()
for f in sorted(glob.glob('sources/pass*/na_cells.csv')):
    NA|={(x['model'],x['field']) for x in csv.DictReader(open(f))}
tot=fil=nna=0;per={}
for r in rows:
    fs=list(dict.fromkeys(['manufacturer','n_skus','fda_submission','product_code','catalog_numbers']+SIZE[r['category']]+SPEC[r['category']]))
    na=[f for f in fs if not r.get(f) and (r['model'],f) in NA];nna+=len(na);fs=[f for f in fs if f not in na]
    n=sum(1 for f in fs if r.get(f));tot+=len(fs);fil+=n;a=per.setdefault(r['category'],[0,0]);a[0]+=n;a[1]+=len(fs)
print('FILL',fil,tot,'(N/A excluded:',nna,')',round(100*fil/tot,1),{k:round(100*a/b) for k,(a,b) in per.items()})
