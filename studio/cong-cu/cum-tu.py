# liệt kê các cụm có tiếng (nghỉ >= .16s) trong từng file + độ trong
import sys,numpy as np,subprocess,parselmouth
for n in sys.argv[1:]:
    f=f'out/giong/{n}.wav'; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,'<f4'); w=240; e=np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1)); th=max(.004,e.max()*.035); on=e>th; R=[]; i=0
    while i<len(on):
        if on[i]:
            j=i; g=0
            while j<len(on) and g<16: g=0 if on[j] else g+1; j+=1
            b=j-g; 
            if b-i>=6: R.append((i/100,b/100))
            i=j
        else: i+=1
    s=parselmouth.Sound(x.astype('f8'),24000); o=[]
    for a,b in R:
        q=s.extract_part(max(0,a-.02),b+.02); h=q.to_harmonicity(); v=h.values[h.values>-100]; p=q.to_pitch(); z=p.selected_array['frequency']; z=z[z>0]; o.append(f'{a:.2f}-{b:.2f}({v.mean() if len(v) else 0:.0f}dB {np.median(z) if len(z) else 0:.0f}Hz)')
    print(n,f'{len(x)/24000:.1f}s',' '.join(o))
