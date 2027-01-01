import sys,numpy as np,subprocess
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,'<f4'); H=240; e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); on=e>.03*np.percentile(e,98); P=[];i=0
    while i<len(on):
        if on[i]:
            j=i;g=0
            while j<len(on) and g<14: g=0 if on[j] else g+1; j+=1
            if j-g-i>=6: P.append((round(i*.01,2),round((j-g)*.01,2)))
            i=j
        else: i+=1
    print(f,round(len(x)/24000,2),len(P),P)
