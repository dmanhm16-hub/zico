"""Tách nhạc nền (bỏ giọng) từ video mẫu bằng UVR MDX-Net Inst HQ3 (onnx), không cần torch.

Chỉ dùng khi bạn có quyền dùng nhạc của video mẫu.
    python3 tach_nhac_mau.py <video_mau_A.mp4>   ->  models/nhac_mau_A.wav
audio.py tự dùng file này làm nhạc nền nếu có (xem MUSIC_FILE)."""
import os, subprocess, sys, tempfile, urllib.request
import numpy as np, soundfile as sf, onnxruntime as ort
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, "models", "UVR-MDX-NET-Inst_HQ_3.onnx")
URL = "https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Inst_HQ_3.onnx"
N_FFT, HOP, DIM_F, DIM_T = 6144, 1024, 3072, 256


def load(src):
    if not src.endswith(".wav"):
        tmp = os.path.join(tempfile.mkdtemp(), "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "2", "-ar", "44100", tmp], check=True)
        src = tmp
    x, sr = sf.read(src, dtype="float32", always_2d=True)
    if sr != 44100:
        x = signal.resample_poly(x, 44100, sr, axis=0)
    if x.shape[1] == 1:
        x = np.repeat(x, 2, 1)
    return x.T


def separate(mix):
    if not os.path.exists(MODEL):
        urllib.request.urlretrieve(URL, MODEL)
    sess = ort.InferenceSession(MODEL, providers=["CPUExecutionProvider"])
    win = signal.get_window("hann", N_FFT, fftbins=True)
    n = mix.shape[1]
    chunk = HOP * (DIM_T - 1)
    trim = N_FFT // 2
    gen = chunk - 2 * trim
    pad = gen - n % gen
    mp = np.concatenate([np.zeros((2, trim)), mix, np.zeros((2, pad)), np.zeros((2, trim))], 1)

    def stft(w):        # -> (1, 4, DIM_F, DIM_T), thứ tự [L_re, L_im, R_re, R_im]
        out = []
        for c in range(2):
            y = np.pad(w[c], (N_FFT // 2, N_FFT // 2), mode="reflect")
            fr = np.lib.stride_tricks.sliding_window_view(y, N_FFT)[::HOP][:DIM_T]
            Z = np.fft.rfft(fr * win, axis=1).T
            out += [Z.real[:DIM_F], Z.imag[:DIM_F]]
        return np.stack(out)[None].astype(np.float32)

    def istft(s):
        res = []
        L = N_FFT + HOP * (DIM_T - 1)
        for c in range(2):
            Z = np.zeros((N_FFT // 2 + 1, DIM_T), complex)
            Z[:DIM_F] = s[2 * c] + 1j * s[2 * c + 1]
            fr = np.fft.irfft(Z.T, n=N_FFT, axis=1) * win
            y = np.zeros(L); ws = np.zeros(L)
            for t in range(DIM_T):
                y[t * HOP:t * HOP + N_FFT] += fr[t]
                ws[t * HOP:t * HOP + N_FFT] += win ** 2
            res.append((y / np.maximum(ws, 1e-8))[N_FFT // 2: N_FFT // 2 + chunk])
        return np.stack(res)

    outs = []
    for i in range(0, n + pad, gen):
        spec = stft(mp[:, i:i + chunk])
        o = sess.run(None, {"input": spec})[0][0]
        o2 = -sess.run(None, {"input": -spec})[0][0]      # khử nhiễu kiểu UVR: trung bình với bản đảo dấu
        outs.append(istft((o + o2) / 2)[:, trim:-trim])
    return np.concatenate(outs, 1)[:, :n] * 1.022


if __name__ == "__main__":
    mix = load(sys.argv[1])
    inst = separate(mix)
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "models", "nhac_mau_A.wav")
    sf.write(dst, inst.T, 44100)
    print("ok", dst, round(mix.shape[1] / 44100, 1), "s")
