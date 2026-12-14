import streamlit as st
import pandas as pd
import json
from engine import parse,analyze,save,feedback,FIX
st.set_page_config(page_title='TestIntel AI',layout='wide')
st.title('TestIntel AI | Failure triage')
st.caption('Evidence-based hypotheses, not verified root causes')
files=st.file_uploader('Upload test reports or logs',type=['xml','json','txt','log'],accept_multiple_files=True)
ai=st.checkbox('Enable external AI analysis (sends redacted diagnostic text to OpenAI)')
st.warning('Redaction is best effort. Remove confidential or personal data before upload.')
if st.button('Analyze failures'):
 results=[]
 for f in files or []:
  try:
   for name,body in parse(f.name,f.getvalue()):
    try: r=analyze(name,body,ai)
    except Exception: r=analyze(name,body); st.warning('AI unavailable; used offline rules.')
    save(r); results.append(r)
  except Exception as e: st.error(f'Could not process {f.name}: {type(e).__name__}')
 st.session_state['results']=results
results=st.session_state.get('results',[])
if results:
 df=pd.DataFrame(results); st.metric('Analyzed items',len(df)); st.bar_chart(df.category.value_counts()); st.dataframe(df,use_container_width=True)
 st.download_button('Export JSON',json.dumps(results,indent=2),'analysis.json')
 for i,r in enumerate(results):
  with st.expander(r['test']+' — '+r['category']):
   st.json(r); c=st.selectbox('Reviewer classification',list(FIX),key=f'c{i}');
   if st.button('Save feedback',key=f'b{i}'): feedback(r['fingerprint'],c); st.success('Saved locally')
