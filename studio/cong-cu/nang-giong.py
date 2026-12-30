# nang-giong.py vao.wav ra.wav nua_cung nhanh [co_gian_len_xuong] : đổi cao độ và nhịp bằng PSOLA (giữ nguyên chất giọng, không méo)
import sys,parselmouth
from parselmouth.praat import call
s=parselmouth.Sound(sys.argv[1]); st=float(sys.argv[3]); nh=float(sys.argv[4]); g=float(sys.argv[5]) if len(sys.argv)>5 else 1
m=call(s,'To Manipulation',.01,75,500); p=call(m,'Extract pitch tier'); med=call(s.to_pitch(.01,75,500),'Get quantile',0,0,.5,'Hertz')
call(p,'Formula',f'{med}*2^({st}/12)*(self/{med})^{g}'); call([p,m],'Replace pitch tier')
if nh!=1: d=call('Create DurationTier','d',0,s.duration); call(d,'Add point',0,1/nh); call([d,m],'Replace duration tier')
call(m,'Get resynthesis (overlap-add)').save(sys.argv[2],'WAV')
