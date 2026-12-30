# do-giong.py file [số_tiếng] : cao độ giữa (Hz), độ lên xuống (nửa cung, độ lệch chuẩn), độ trong HNR, tiếng/phút
import sys,parselmouth,numpy as np
def do(s,n=0):
    f=s.to_pitch(.01,75,500).selected_array['frequency']; f=f[f>0]; st=12*np.log2(f/np.median(f)); h=s.to_harmonicity_cc(.01,75).values; h=h[h>0]
    x=s.values.mean(0); H=int(.02*s.sampling_frequency); e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); k=np.where(e>.03*np.percentile(e,98))[0]; T=(k[-1]-k[0]+1)*.02
    return float(np.median(f)),float(st.std()),float(h.mean()),T,(n/T*60 if n else 0)
if __name__=='__main__':
    r=do(parselmouth.Sound(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 0); print(sys.argv[1],'cao do %.0f Hz | len xuong %.1f | HNR %.1f | dai %.1f s | %.0f tieng/phut'%r)
