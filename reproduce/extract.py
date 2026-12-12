"""Recompute the December 12 research tables from the local, dated downloads."""
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal as D,ROUND_HALF_UP
import csv,re
from pypdf import PdfReader
from openpyxl import load_workbook
src=Path('sources')
ev=Path('evidence')
ev.mkdir(exist_ok=True)

def table(name,columns,rows):
    with (ev/(name+'.csv')).open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(columns.split())
        writer.writerows(rows)

# Read the monetary values and status from separate tables on consecutive PDF pages.
doc=PdfReader(src/'oig.pdf')
pages={n:' '.join(doc.pages[n-1].extract_text().split()).replace('‑','-') for n in (18,19,20)}
money={}
for n in (18,19):
    for item in re.split('DODIG-',pages[n])[1:]:
        m=re.match(r'(\d{4}-\d{3}) (?:No|Undetermined|Generally2) (.+)',item)
        if not m:continue
        audit,tail=m.groups()
        nums=tail.replace('$','').replace('See footnote 1','withheld').replace('See footnote 3','footnote3').split()[:4]
        values=[('4342' if x=='footnote3' else 'withheld' if x=='withheld' else str(int(D(x)*1000000))) for x in nums]
        money[audit]=[*values,n]
assert len(money)==18
rows=[]
for item in pages[20].split('DODIG-')[1:]:
    m=re.match(r'(\d{4}-\d\d) ?(\d) (\d+) (\d+|—) (\d+|—)',item)
    if not m:continue
    a,b,total,closed,op=m.groups()
    closed,op=[int(x.replace('—','0')) for x in (closed,op)]
    assert closed+op==int(total)
    rows.append([a+b,*money.get(a+b,['not in table']*4+['']),closed,op,'2024-03','2024-05-01'])
table('defense','audit potential_usd questioned_usd better_use_usd realized_usd pdf_page_table4 closed open money_as_of status_as_of',rows)

