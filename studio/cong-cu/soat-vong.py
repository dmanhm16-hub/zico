# soat-vong.py file.wav... : chỗ nối cuối->đầu có lách cách không, và năng lượng từng 4 ô nhịp (128 nhịp/phút)
import sys,numpy as np,subprocess
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4'); d=np.abs(np.diff(np.r_[x[-4800:],x[:4800]])); n=int(48000*7.5)
    dd=np.abs(np.diff(np.r_[x,x[:1]])); print(f,round(len(x)/48000,4),'s | buoc nhay o cho noi %.4f, xep hang %.1f%% (100=lon nhat), quanh no toi da %.4f'%(dd[-1],100*(dd<dd[-1]).mean(),d.max()),'| dB tung 4 o nhip',[round(float(20*np.log10(np.sqrt((x[i:i+n]**2).mean())+1e-9)),1) for i in range(0,len(x)-n//2,n)],'| NaN',int(np.isnan(x).sum()))
