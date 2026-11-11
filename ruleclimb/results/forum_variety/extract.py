# threads.xlsx -> threads.json (all threads) and rules.txt (distinct 2-state INT rules without B0, casim-parsed)
import openpyxl, json, sys
import os; sys.path.insert(0,os.environ.get("CASIM_DIR",os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../../casim"))); import casim as C
wb=openpyxl.load_workbook("threads.xlsx",read_only=True,data_only=True)
rows=list(wb["Threads"].iter_rows(values_only=True)); h=rows[0]
T=[]; rules={}; skip={'gen':0,'b0':0,'bad':0}
for r in rows[1:]:
    d=dict(zip(h,r)); t={k:d[k] for k in ('Topic_ID','Title','Author','Replies','Created_Year','Age_Days','Rule_Status','Rule_Canonical','Gen_States','Use_In_Stats','Dist_From_Life','Total_Transitions')}
    t['Created']=str(d['Created_UTC']); t['rule']=None
    if d['Rule_Status']=='Decoded':
        if d['Gen_States']: skip['gen']+=1
        elif d['B0']==1: skip['b0']+=1
        else:
            try: n=C.Rule(d['Rule_Canonical']).name; t['rule']=n; rules[n]=1
            except Exception as e: skip['bad']+=1; print("unparsed",d['Rule_Canonical'],e)
    T.append(t)
json.dump(T,open("threads.json","w")); open("rules.txt","w").write("\n".join(rules)+"\n")
print(len(T),"threads,",sum(1 for t in T if t['rule']),"with usable rule,",len(rules),"distinct; skipped",skip)
