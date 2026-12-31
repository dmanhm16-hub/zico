# khoi-phuc.py [thư mục đích=out/giong] : giải các file giọng .flac ra .wav để giong_vai.py, nen.py dùng lại. Chạy trong studio/
import os,sys,glob,shutil,soundfile as sf
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'giong'); D=sys.argv[1] if len(sys.argv)>1 else 'out/giong'; os.makedirs(D,exist_ok=True); n=0
for f in glob.glob(G+'/*.flac'):
    r=os.path.join(D,os.path.basename(f)[:-5]+'.wav')
    if os.path.exists(r): continue
    t=sf.info(f).subtype; x,sr=sf.read(f,dtype='int16' if t=='PCM_16' else 'float32'); sf.write(r,x,sr,subtype='PCM_16' if t=='PCM_16' else 'FLOAT'); n+=1
for f in glob.glob(G+'/*.json'): shutil.copy(f,D)
print('da khoi phuc',n,'file vao',D)
