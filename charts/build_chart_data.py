"""Regenerate the derived chart datasets of Chapter 15 from data/mlperf_inference, data/token_prices, data/rebound and charts/cost_model_15.yaml.

Run from anywhere: python3 charts/build_chart_data.py. NUM maps the researchers' provisional source keys (the keys of the claims ledger research/claims_15.md: plain numbers and the C, D, X and OV prefixes) to the canonical source numbers of docs/29_references.md, matched by address (see research/final_report_G6.md). The script refuses to run if a number is not an entry of docs/29_references.md."""
NUM = {'1509': '181', '1543': '43', 'C1562': '541', '1544': '148', 'C1563': '119', 'C1564': '124', '1546': '44', 'C1566': '45', 'C1565': '152', '1545': '47', '1548': '149', '1547': '151', 'C1567': '633', '1549': '49', 'C1569': '778', '1550': '160', 'C1570': '779', '1551': '48', '1552': '137', '1553': '544', '1556': '545', '1555': '546', 'C1568': '153', '1559': '780', '1519': '781', '1513': '782', '1507': '29', '1510': '783', '1517': '179', '1518': '34', '1501': '784', '1502': '785', '1503': '776', '1504': '786', '1505': '787', '1506': '353', '1521': '36', '1524': '788', '1525': '789', '1557': '790', 'C1580': '791', '1558': '792', 'C1574': '793', 'C1575': '777', 'C1573': '624', '1511': '794', '1520': '28', '1528': '795', '1529': '796', '1534': '50', '1533': '51', '1594': '797', 'OV08': '798', 'X19': '799', '1593': '234', 'OV10': '800', 'OV11': '801', 'OV12': '802', '1598': '803', '1599': '141', 'OV01': '142', 'OV02': '1298', 'OV03': '1297', 'D1561': '804', 'D1563': '805', 'D1565': '806', 'D1566': '807', 'X6': '808', 'D1569': '809', 'D1572': '810', 'X12': '811', 'D1570': '59', 'D1574': '812', 'D1564': '813', 'X14': '814', 'D1573': '815', 'D1568': '56', 'D1571': '57', 'D1580': '816', 'D1578': '817', 'D1576': '818', 'D1577': '819', 'D1579': '820', '1581': '821', '1582': '822', '1583': '823', '1584': '824', '1585': '825', '1586': '826', '1587': '827', '1588': '828', '1589': '829', '1590': '830', '1591': '831', '1592': '832', '1560': '73', '1526': '833', 'AIACT': '140'}
"""Generate derived chart datasets (run from the repository root via build_all.py). Source numbers are the canonical numbers of docs/29_references.md."""
import csv, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def write(path,header,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with open(path,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(header); w.writerows(rows)

def llama(num):
    rows=list(csv.DictReader(open(ROOT/'data/mlperf_inference/tidy.csv')))
    sel=[('H100 SXM','NVIDIA','H100-SXM',8),('H200 SXM','NVIDIA','H200-SXM',8),('B200 SXM','NVIDIA','B200-SXM',8),('B300 SXM','NVIDIA','B300-SXM',8),
         ('GB200 NVL72','NVIDIA','GB200',72),('GB300 NVL72','NVIDIA','GB300',72),
         ('MI300X','AMD','MI300X',8),('MI325X','AMD','MI325X',8),('MI355X','AMD','MI355X',8)]
    label={'v4.0':'v4.0 Mar 2024','v4.1':'v4.1 Aug 2024','v5.0':'v5.0 Apr 2025','v5.1':'v5.1 Sep 2025','v6.0':'v6.0 Apr 2026','v6.1':'v6.1 Sep 2026'}
    rsrc={'v4.0':'1501','v4.1':'1502','v5.0':'1503','v5.1':'1504','v6.0':'1505','v6.1':'1506'}
    out=[]
    for r in rows:
        if r['benchmark']!='llama2-70b-99.9' or r['category']!='available' or r['scenario'] not in('Offline','Server'): continue
        for lab,vendor,key,n in sel:
            if key in r['accelerator'] and int(r['accelerators_in_system'])==n and not (key=='MI300X' and 'MI350' in r['accelerator']):
                prec=r['precision']
                prec='not stated' if prec.startswith('not stated') else re.sub('^fp','FP',prec)
                sub=re.search(r'submitter ([^;]+);',r['notes']); sub=sub.group(1).strip() if sub else 'not recorded'
                out.append([r['round'],label[r['round']],r['date'],r['scenario'],vendor,lab,n,r['system_tokens_per_s'],r['tokens_per_s_per_accelerator'],prec,num[rsrc[r['round']]],'E1 (derived per accelerator)',sub,'no' if r['round']=='v6.1' else 'yes'])
    order={k:i for i,k in enumerate(label)}
    out.sort(key=lambda x:(x[4],x[5],x[3],order[x[0]]))
    # sanity: unique cells
    cells={(x[0],x[3],x[5]) for x in out}; assert len(cells)==len(out),'duplicate cells'
    write(ROOT/'data/llama2_70b_series/tidy.csv',['round','round_label','date','scenario','vendor','accelerator','accelerators_in_system','system_tokens_per_s','tokens_per_s_per_accelerator','weights_precision','source_id','grade','submitter','in_compatibility_range'],out)
    return len(out)

def prices(num):
    rows=list(csv.DictReader(open(ROOT/'data/token_prices/tidy.csv')))
    keep={('OpenAI','gpt-4 (8k)'):'D1561',('OpenAI','gpt-4-turbo'):'D1563',('OpenAI','gpt-4o (gpt-4o-2024-05-13)'):'D1565',('OpenAI','gpt-4o (gpt-4o-2024-08-06)'):'D1565',
          ('OpenAI','gpt-4o-mini'):'D1564',('OpenAI','gpt-5'):'D1566',('OpenAI','gpt-5-nano'):'D1566',('OpenAI','gpt-5.5'):'X6',
          ('Anthropic','claude-3-opus'):'D1569',('Anthropic','claude-opus-4.5'):'D1572',('Anthropic','claude-opus-5.5'):'X12',
          ('Google','gemini-1.5-flash (after cut)'):'D1574',('Google','gemini-2.5-flash'):'X14'}
    lab={'gpt-4 (8k)':'GPT-4','gpt-4-turbo':'GPT-4 Turbo','gpt-4o (gpt-4o-2024-05-13)':'GPT-4o (May 2024)','gpt-4o (gpt-4o-2024-08-06)':'GPT-4o (Aug 2024)','gpt-4o-mini':'GPT-4o mini','gpt-5':'GPT-5','gpt-5-mini':'GPT-5 mini','gpt-5-nano':'GPT-5 nano','gpt-5.5':'GPT-5.5','gpt-5.5-pro':'GPT-5.5 Pro',
         'claude-3-opus':'Claude 3 Opus','claude-3-sonnet':'Claude 3 Sonnet','claude-3-haiku':'Claude 3 Haiku','claude-opus-4.5':'Opus 4.5','claude-opus-5.5':'Opus 5.5','gemini-1.5-flash (after cut)':'Gemini 1.5 Flash (cut)','gemini-2.5-flash':'Gemini 2.5 Flash'}
    show=set(lab.values())
    out=[]
    for r in rows:
        k=(r['provider'],r['model'])
        if k in keep and re.fullmatch(r'\d{4}-\d{2}-\d{2}',r['date_available']):
            m=lab[r['model']]
            out.append([r['provider'],m,r['date_available'],r['input_usd_per_mtok'],r['output_usd_per_mtok'],num[keep[k]],r['grade'],m if m in show else '','list price'])
    # derived marker: Opus 5.5 output price per the same text as under the pre-4.7 tokenizer (about 30 per cent more tokens, source 59); approximate
    out.append(['Anthropic','Opus 5.5 per same text as Opus 4.5','2026-09-22','','26.00',num['D1570'],'E5 (derived, approximate)','Opus 5.5 per same text (about 26)','adjusted'])
    out.sort(key=lambda x:(x[0],x[2]))
    write(ROOT/'data/hosted_model_prices/tidy.csv',['provider','model','date_announced','input_usd_per_mtok','output_usd_per_mtok','source_id','grade','label','kind'],out)
    return len(out)

def rebound(num):
    out=[
     ['tokens','Google tokens per month (vendor-reported, lower bound)','2024-05-01',9.7e12,'tokens per month','E4',num['1581'],'about May 2024, as restated at I/O 2025 ("across our products and APIs") and at I/O 2026 ("across our surfaces")','products and APIs'],
     ['tokens','Google tokens per month (vendor-reported, lower bound)','2025-05-20',4.8e14,'tokens per month','E4',num['1581'],'I/O 2025: no scope phrase; the Q2 2025 post says "across our surfaces"','no scope phrase'],
     ['tokens','Google tokens per month (vendor-reported, lower bound)','2025-07-23',9.8e14,'tokens per month','E4',num['1582'],'"monthly tokens", no scope phrase','no scope phrase'],
     ['tokens','Google tokens per month (vendor-reported, lower bound)','2025-10-29',1.3e15,'tokens per month','E4',num['1583'],'"monthly tokens", no scope phrase','no scope phrase'],
     ['tokens','Google tokens per month (vendor-reported, lower bound)','2026-05-19',3.2e15,'tokens per month','E4',num['1584'],'no scope phrase','no scope phrase'],
     ['electricity','US data centres (LBNL)','2018-07-01',76,'TWh a year','E2 (model estimate)',num['1591'],'observed estimate, 2024 report',''],
     ['electricity','US data centres (LBNL)','2023-07-01',176,'TWh a year','E2 (model estimate)',num['1591'],'observed estimate, 2024 report',''],
     ['electricity','US data centres (LBNL)','2024-07-01',192,'TWh a year','E2 (model estimate)',num['1592'],'observed estimate, 2025 update (earlier years revised slightly down in that report)',''],
     ['electricity','US data centres (LBNL)','2030-07-01',649,'TWh a year','E2 (scenario)',num['1592'],'Reference Case scenario',''],
     ['electricity','World data centres (IEA)','2024-07-01',415,'TWh a year','E2 (model estimate)',num['1589'],'observed estimate',''],
     ['electricity','World data centres (IEA)','2030-07-01',945,'TWh a year','E2 (scenario)',num['1589'],'Base Case scenario',''],
    ]
    # panel, series, date, value, unit, grade, source_id, note ; kind column derived from grade
    rows=[[p,s,d,v,u,g,sid,n,('scenario' if 'scenario' in g else 'estimate'),sc] for p,s,d,v,u,g,sid,n,sc in out]
    write(ROOT/'data/rebound_panels/tidy.csv',['panel','series','date','value','unit','grade','source_id','note','kind','scope_wording'],rows)
    return len(rows)


def cost(num):
    import importlib.util
    spec=importlib.util.spec_from_file_location('cm',ROOT/'charts/cost_model_15.py'); cm=importlib.util.module_from_spec(spec)
    sys.argv=['x',str(ROOT/'charts/cost_model_15.yaml')]; spec.loader.exec_module(cm)
    acc=cm.a['accelerators']; rows=[]
    combos=(('h100_sxm','H100 SXM, FP8',(('aws_stockholm_on_demand','AWS Stockholm on-demand'),('nebius_on_demand','Nebius on-demand'),('aws_reserved_3y_no_upfront','AWS Stockholm 3-year reserved'))),
            ('b200_sxm','B200 SXM, FP4',(('aws_stockholm_on_demand','AWS Stockholm on-demand'),('nebius_on_demand','Nebius on-demand'))))
    for u in [x/100 for x in range(5,101,5)]:
        for name,label,bases in combos:
            for basis,bl in bases:
                rows.append([label,bl,u,round(cm.rented_eur_per_mtok(acc[name],basis,u),4),num['OV08'] if basis.startswith('nebius') else num['1594']])
    write(ROOT/'data/cost_per_mtok/tidy.csv',['accelerator','price_basis','utilisation','eur_per_mtok','price_source_id'],rows)

def check_numbers(num):
    refs=set(re.findall(r'\{#source-(\d+)\}',(ROOT/'docs/29_references.md').read_text(encoding='utf-8')))
    missing=sorted({v for v in num.values() if v not in refs},key=int)
    assert not missing, 'source numbers not in docs/29_references.md: %s'%missing

if __name__=='__main__':
    check_numbers(NUM)
    llama(NUM); prices(NUM); rebound(NUM); cost(NUM)
