# đo từng cụm lời (tách theo khoảng lặng): độ to, cao độ, độ lên xuống
import sys,subprocess,numpy as np
for fn in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',fn,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'<f4')
    e=np.array([np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,160)]); on=e>.012; S=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+13].any(): j+=1
            if j-i>8:S.append((i,j))
            i=j
        else:i+=1
    print(fn,'%.2fs'%(len(x)/16e3))
    for a,b in S:
        y=x[a*160:b*160]; f=[]
        for i in range(0,len(y)-640,160):
            w=y[i:i+640]*np.hanning(640); q=np.correlate(w,w,'full')[639:]; k=40+np.argmax(q[40:200])
            if q[k]>.45*q[0]>0 and np.sqrt((w**2).mean())>.008: f.append(16000/k)
        f=np.array(f) if len(f) else np.array([1]); print('  %.2f-%.2f  %5.1f dB  f0 %3d  tren %3d  duoi %3d'%(a/100,b/100,20*np.log10(np.sqrt((y**2).mean())),np.median(f),np.percentile(f,90),np.percentile(f,10)))
