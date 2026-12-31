import sys,numpy as np,librosa,cv2
R=[]
for p in sys.argv[2:]:
    x,sr=librosa.load(p,sr=22050,offset=6,duration=9); X=librosa.power_to_db(librosa.feature.melspectrogram(y=x,sr=sr,n_mels=160,hop_length=140,fmax=11000),ref=np.max,top_db=75); R.append(cv2.applyColorMap(((X[::-1]+75)/75*255).astype('uint8'),cv2.COLORMAP_MAGMA))
w=min(r.shape[1] for r in R); cv2.imwrite(sys.argv[1],np.vstack([cv2.resize(r[:,:w],(1400,260)) for r in R]))
