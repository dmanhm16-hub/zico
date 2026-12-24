"""Lời kể: (mã, giây bắt đầu trong phim, câu). Dùng: python loi_ke.py <thư mục giọng .onnx> <thư mục ra>"""
LOI = [
 ('k1', 4.4, 'Trên ngọn đồi phủ đầy tuyết, có một chú gấu len tên là Nâu.'),
 ('k2', 9.9, 'Nâu không có khăn, cũng chẳng có bạn. Chú lạnh lắm!'),
 ('k3', 16.0, 'Bỗng nhiên, một cuộn len đỏ lăn tới.'),
 ('k4', 27.5, 'Cuộn len bay vòng quanh Nâu, rồi tự đan thành một chiếc khăn thật dài.'),
 ('k5', 34.5, 'Ấm quá đi mất!'),
 ('k6', 39.3, 'Nhưng sau gốc cây, có một bạn thỏ nhỏ đang run.'),
 ('k7', 44.7, 'Nâu nhìn chiếc khăn, rồi mỉm cười.'),
 ('k8', 49.0, 'Chú tháo một nửa chiếc khăn, tặng cho bạn thỏ.'),
 ('k9', 57.4, 'Đêm ấy, tuyết vẫn rơi. Nhưng không còn ai thấy lạnh nữa.'),
]
if __name__ == '__main__':
    import sys, wave, glob
    from piper import PiperVoice, SynthesisConfig
    v = PiperVoice.load(glob.glob(sys.argv[1] + '/*.onnx')[0]); c = SynthesisConfig(length_scale=1.42, noise_scale=.5, noise_w_scale=.333)
    for k, _, s in LOI:
        with wave.open(f'{sys.argv[2]}/{k}.wav', 'wb') as w: v.synthesize_wav(s, w, syn_config=c)
