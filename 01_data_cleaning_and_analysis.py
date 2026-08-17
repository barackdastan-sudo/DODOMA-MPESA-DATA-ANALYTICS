# Dodoma MPesa Data Analytics Project
# Reproduce the cleaning/analysis workflow with:
# pandas, numpy, re

import pandas as pd, numpy as np, re

INPUT_FILE = 'dodoma 1.xlsx'
OUTPUT_FILE = 'dodoma_cleaned_for_bi.csv'

raw = pd.read_excel(INPUT_FILE)
rows=[]; cur=None
for _,r in raw.iterrows():
    v=r.tolist(); d=v[0]
    if pd.notna(d) and re.fullmatch(r'\\d{2}-\\d{2}-\\d{4}',str(d)):
        if cur: rows.append(cur)
        cur={'Date':pd.to_datetime(d,format='%d-%m-%Y'),'Voucher_No':v[1],
             'Ledger_Code':v[2],'parts':[v[3]] if pd.notna(v[3]) else [],
             'Debit':v[4],'Credit':v[5],'Balance':v[6],'Balance_Type':v[7]}
    elif cur is not None and pd.notna(v[3]): cur['parts'].append(v[3])
if cur: rows.append(cur)

df=pd.DataFrame(rows)
df['Narration']=df['parts'].apply(lambda x:' '.join(map(str,x)).strip())
for c in ['Debit','Credit','Balance']:
    df[c]=pd.to_numeric(df[c].astype(str).str.replace(',','',regex=False)
                        .str.extract(r'([-\\d.]+)',expand=False),errors='coerce').fillna(0)
df['Net_Flow']=df['Credit']-df['Debit']
df['Transaction_Type']=np.where(df['Credit']>0,'Inflow',np.where(df['Debit']>0,'Outflow','Other'))
df['Month']=df['Date'].dt.to_period('M').astype(str)
df['Balance_Signed']=np.where(df['Balance_Type'].eq('Dr'),-df['Balance'],df['Balance'])
df.to_csv(OUTPUT_FILE,index=False)
print(df.groupby('Month').agg(Transactions=('Voucher_No','count'),Inflow=('Credit','sum'),
Outflow=('Debit','sum'),Net_Flow=('Net_Flow','sum'),Closing_Balance=('Balance_Signed','last')))
