"""Step 1 of the data cleaning: read the raw extracts in data/raw/ and write tidy
CSV files to data/clean/. Written with AI assistance (Claude), as the course allows.

Each StatCan .txt extract has one data series per line: series code | start month | values.
This script maps the series codes to agency/city names, spreads the values over months,
and reshapes each table to one row per place x month.

Run from the repository's top folder:   python data_cleaning/01_build_clean.py
Needs: Python 3 with pandas and numpy.
"""
import pandas as pd, numpy as np, os, sys
R='data/raw'; O='data'
os.makedirs(f'{O}/clean',exist_ok=True)
def months(start,n): return pd.period_range(start,periods=n,freq='M').astype(str)
def parse_vals(s): return [float(x) if x!='' else np.nan for x in s.split(',')]

# ---------- transit by agency (23-10-0307) ----------
AG={1:('Trius Transit (PEI)','Charlottetown'),2:('Halifax Transit','Halifax'),16:('Codiac Transpo','Moncton'),3:('Saint John Transit','Saint John'),
4:('RTL (Longueuil)','Montreal'),5:('STM','Montreal'),17:('STL (Laval)','Montreal'),6:('TTC','Toronto'),7:('Metrolinx (GTHA)','Toronto'),
18:('Winnipeg Transit','Winnipeg'),8:('Regina Transit','Regina'),9:('Edmonton Transit Service','Edmonton'),10:('Calgary Transit','Calgary'),
11:('Leduc Transit','Edmonton'),12:('TransLink','Vancouver'),13:('BC Transit Victoria','Victoria'),14:('Whitehorse Transit','Whitehorse'),15:('Yellowknife Transit','Yellowknife')}
rows=[]
for line in open(f'{R}/t23100307.txt'):
    coord,vec,start,vals=line.strip().split('|'); c=coord.split('.'); a=int(c[1]); v=int(c[3])
    for m,x in zip(months(start,45),parse_vals(vals)):
        rows.append(dict(agency_id=a,agency=AG[a][0],cma=AG[a][1],month=m,var='revenue_excl_subsidies_thousand_cad' if v==1 else 'passenger_trips_thousand',value=x))
ag=pd.DataFrame(rows).pivot_table(index=['agency_id','agency','cma','month'],columns='var',values='value',dropna=False).reset_index()
ag.columns.name=None; ag=ag.sort_values(['agency','month'])
ag.to_csv(f'{O}/clean/transit_agency_monthly_statcan_23100307.csv',index=False)

# ---------- national/regional (23-10-0251) + population + census ----------
nat=[];pop=[]
for line in open(f'{R}/pop_nat.txt'):
    p=line.strip().split('|')
    if p[0]=='23100251':
        g,_,v=p[1].split('.'); geo={'1':'Canada','3':'Quebec and Ontario'}[g]
        for m,x in zip(months(p[2],int(p[3])),parse_vals(p[4])):
            nat.append(dict(geo=geo,month=m,var='revenue_excl_subsidies_million_cad' if v=='1' else 'passenger_trips_million',value=x))
    else:
        name=p[2]
        for y,x in zip(range(2017,2026),parse_vals(p[5])): pop.append(dict(geo_statcan=name,year=y,population_july1=int(x)))
nat=pd.DataFrame(nat).pivot_table(index=['geo','month'],columns='var',values='value',dropna=False).reset_index(); nat.columns.name=None
nat.to_csv(f'{O}/clean/urban_transit_national_monthly_statcan_23100251.csv',index=False)
CMAMAP={'Canada':'Canada',"St. John's":"St. John's",'Halifax':'Halifax','Moncton':'Moncton','Saint John':'Saint John','Charlottetown':'Charlottetown',
'Québec':'Quebec City','Montréal':'Montreal','Ottawa':'Ottawa-Gatineau','Toronto':'Toronto','Hamilton':'Hamilton','Kitchener':'Kitchener-Cambridge-Waterloo',
'London':'London','Winnipeg':'Winnipeg','Regina':'Regina','Saskatoon':'Saskatoon','Calgary':'Calgary','Edmonton':'Edmonton','Vancouver':'Vancouver',
'Victoria':'Victoria','Whitehorse':'Whitehorse','Yellowknife':'Yellowknife'}
def cma_of(name):
    for k,v in CMAMAP.items():
        if name.startswith(k): return v
    return None
pop=pd.DataFrame(pop); pop['cma']=pop.geo_statcan.map(cma_of); pop=pop[pop.cma.notna()]
pop[['cma','geo_statcan','year','population_july1']].sort_values(['cma','year']).to_csv(f'{O}/clean/population_cma_annual_statcan_17100148.csv',index=False)

cen=[]
for line in open(f'{R}/census_fed.txt'):
    gid,name,tot,fed,defn,other=line.strip().split('|')
    cen.append(dict(cma=cma_of(name),geo_statcan=name,employed_total_2021=int(tot),fed_public_admin_911=int(fed),fed_defence_9111=int(defn),fed_nondefence_9112_9119=int(other)))
cen=pd.DataFrame(cen)
cen['fed_share_all_911']=cen.fed_public_admin_911/cen.employed_total_2021
cen['fed_share_excl_defence']=cen.fed_nondefence_9112_9119/cen.employed_total_2021
# ---------- TBS region ----------
tbs=[]
for line in open(f'{R}/tbs_region.txt'):
    y,g,cpa,sa,nonex,ex=line.strip().split('|')
    tbs.append(dict(year_march31=int(y),region_of_work=g,core_public_admin=int(cpa),separate_agencies=int(sa),non_executives=int(nonex),executives=int(ex),total=int(cpa)+int(sa)))
tbs=pd.DataFrame(tbs); tbs.to_csv(f'{O}/clean/federal_public_service_by_region_tbs.csv',index=False)

# ---------- LFS ----------
LFSG={1:'Canada',3:"St. John's",6:'Halifax',8:'Moncton',9:'Saint John',13:'Quebec City',17:'Montreal',19:'Ottawa-Gatineau',20:'Ottawa-Gatineau (Quebec part)',
21:'Ottawa-Gatineau (Ontario part)',26:'Toronto',27:'Hamilton',29:'Kitchener-Cambridge-Waterloo',32:'London',38:'Winnipeg',40:'Regina',41:'Saskatoon',44:'Calgary',46:'Edmonton',52:'Vancouver',53:'Victoria'}
lfs=[]
for line in open(f'{R}/lfs.txt'):
    gv,start,n,vals=line.strip().split('|'); g,v=map(int,gv.split('.'))
    for m,x in zip(months(start,int(n)),parse_vals(vals)):
        lfs.append(dict(cma=LFSG[g],month=m,var='lfs_employment_thousands' if v==3 else 'lfs_unemployment_rate',value=x))
lfs=pd.DataFrame(lfs).pivot_table(index=['cma','month'],columns='var',values='value').reset_index(); lfs.columns.name=None
lfs.to_csv(f'{O}/clean/lfs_cma_monthly_3mma_sa_statcan_14100459.csv',index=False)

# ---------- CPI & gas ----------
CPIG={2:'Canada',8:'Halifax',12:'Quebec City',13:'Montreal',15:'Ottawa-Gatineau (Ontario part)',16:'Toronto',19:'Winnipeg',21:'Regina',22:'Saskatoon',24:'Edmonton',25:'Calgary',27:'Vancouver',28:'Victoria'}
CPIP={2:'cpi_all_items',184:'cpi_gasoline',194:'cpi_public_transportation',195:'cpi_local_commuter_transportation'}
GASG={20:'Canada',4:'Halifax',6:'Quebec City',7:'Montreal',8:'Ottawa-Gatineau (Ontario part)',9:'Toronto',11:'Winnipeg',12:'Regina',13:'Saskatoon',14:'Edmonton',15:'Calgary',16:'Vancouver',17:'Victoria'}
cpi=[];gas=[]
for line in open(f'{R}/cpi_gas.txt'):
    pid,gv,start,n,vals=line.strip().split('|'); g,v=map(int,gv.split('.'))
    for m,x in zip(months(start,int(n)),parse_vals(vals)):
        if pid=='18100004': cpi.append(dict(geo=CPIG[g],month=m,var=CPIP[v],value=x))
        else: gas.append(dict(geo=GASG[g],month=m,gas_regular_self_serve_cents_per_litre=x))
cpi=pd.DataFrame(cpi).pivot_table(index=['geo','month'],columns='var',values='value').reset_index(); cpi.columns.name=None
cpi.to_csv(f'{O}/clean/cpi_monthly_statcan_18100004.csv',index=False)
gas=pd.DataFrame(gas); gas.to_csv(f'{O}/clean/gas_prices_monthly_statcan_18100001.csv',index=False)

# ---------- OC Transpo ----------
oc=pd.read_csv(f'{R}/octranspo.csv')
oc['month']=pd.to_datetime(oc.Year.astype(str)+'-'+oc.Month,format='%Y-%B').dt.to_period('M').astype(str)
oc['octranspo_conventional_ridership']=oc['Ridership - Conventional'].str.replace(',','').astype(int)
oc[['month','octranspo_conventional_ridership']].to_csv(f'{O}/clean/octranspo_ridership_monthly_2019_2022.csv',index=False)

# ---------- exposure table ----------
ncr=tbs[tbs.region_of_work=='National Capital Region'].set_index('year_march31').total
lfs_ott=lfs[lfs.cma=='Ottawa-Gatineau'].assign(year=lambda d:d.month.str[:4].astype(int),mm=lambda d:d.month.str[5:7])
lfs_ott_mar=lfs_ott[lfs_ott.mm=='03'].set_index('year').lfs_employment_thousands
exp=cen.copy()
exp['tbs_ncr_fps_2026']=np.where(exp.cma=='Ottawa-Gatineau',ncr.get(2026),np.nan)
exp['tbs_ncr_share_of_lfs_employment_mar2026']=np.where(exp.cma=='Ottawa-Gatineau',ncr.get(2026)/(lfs_ott_mar.get(2026)*1000),np.nan)
exp=exp.sort_values('fed_share_excl_defence',ascending=False)
exp.to_csv(f'{O}/clean/federal_exposure_cma.csv',index=False)

print('Wrote cleaned files to', f'{O}/clean')
