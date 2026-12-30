import re,sys,json,difflib,numpy as np,soundfile as sf
from pocketsphinx import Decoder
from scipy.signal import resample_poly
T=re.sub(r'\[[^\]]*\]','',open(sys.argv[2]).read()); W=[w for w in T.replace('…','...').split()]
x,r=sf.read(sys.argv[1]); y=resample_poly(x,2,3); y=(np.clip(y/np.abs(y).max()*.8,-1,1)*32767).astype(np.int16).tobytes()
n=lambda s:re.sub(r"[^a-z']",'',s.lower().replace('-',' ').replace(' ','')) 
toks=[];own=[]
for i,w in enumerate(W):
    for p in re.sub(r"[^a-z' -]",'',{'1518,':'fifteen eighteen','PHONK!':'funk'}.get(w,w).lower()).replace('-',' ').split(): toks.append(p); own.append(i)
d=Decoder(samprate=16000,lm=None,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
for w in set(toks):
    if d.lookup_word(w) is None: print('no pron',w)
d.set_align_text(' '.join(toks)); d.start_utt(); d.process_raw(y,full_utt=True); d.end_utt()
seg=[(re.sub(r'\(\d+\)','',s.word),s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word[0] not in '<([' and s.word!='(NULL)']
print(len(W),'words',len(toks),'tokens',len(seg),'aligned','dur %.2f'%(len(x)/r))
out={}
for (w,a,b),i in zip(seg,own): out.setdefault(i,[W[i],a,b])[2]=b
print(' '.join(f'{a:.2f}:{w}' for w,a,b in out.values())); json.dump(list(out.values()),open('raw.json','w'))
