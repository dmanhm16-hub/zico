#!/bin/bash
# Downloads voices, fonts and tools into $WORK. Needs python3, node, ffmpeg, apt.
set -e; : "${WORK:?set WORK first}"; mkdir -p "$WORK/fonts" "$WORK/models"; cd "$WORK"; H=https://huggingface.co
g(){ mkdir -p "$(dirname "$2")"; [ -s "$2" ] || curl -sfL --retry 3 -o "$2" "$1"; }
python3 -m venv venv
venv/bin/pip install -q torch "transformers<5" pyopenjtalk-plus loguru num2words numba "pydantic>=2" pyworld-prebuilt safetensors soundfile scipy faster-whisper jieba cn2an cmudict pypinyin g2p-en mido
venv/bin/pip install -q --no-deps style-bert-vits2
apt-get install -y -qq fluidsynth fluid-soundfont-gm
npm init -y >/dev/null; npm i @napi-rs/canvas
for f in config.json model.safetensors special_tokens_map.json tokenizer_config.json vocab.txt; do g $H/ku-nlp/deberta-v2-large-japanese-char-wwm/resolve/main/$f models/bert/$f; done
v(){ for f in config.json style_vectors.npy; do g $H/$2/$f models/$1/$f; done; g $H/$2/$3 models/$1/m.safetensors; }
J=litagin/style_bert_vits2_jvnv/resolve/main
v ami litagin/sbv2_koharune_ami/resolve/main/koharune-ami koharune-ami.safetensors
v amitaro litagin/sbv2_amitaro/resolve/main/amitaro amitaro.safetensors
v F1 $J/jvnv-F1-jp jvnv-F1-jp_e160_s14000.safetensors; v F2 $J/jvnv-F2-jp jvnv-F2_e166_s20000.safetensors
v M1 $J/jvnv-M1-jp jvnv-M1-jp_e158_s14000.safetensors; v M2 $J/jvnv-M2-jp jvnv-M2-jp_e159_s17000.safetensors
for f in config.json model.bin tokenizer.json vocabulary.txt; do g $H/Systran/faster-whisper-small/resolve/main/$f models/wh/$f; done
F=https://fonts.gstatic.com/s
g $F/kiwimaru/v21/R70djykGkuuDep-hRg6gbCm0Vw.ttf fonts/Kiwi.ttf; g $F/kleeone/v14/LDI2apCLNRc6A8oT4pbYF8Os.ttf fonts/Klee.ttf; g $F/yuseimagic/v17/yYLt0hbAyuCmoo5wlhPkpjHR.ttf fonts/Yusei.ttf
g $F/zenmarugothic/v20/o-0XIpIxzW5b-RxT-6A8jWAtCp-cUW1CPA.ttf fonts/Zen700.ttf; g $F/zenmarugothic/v20/o-0XIpIxzW5b-RxT-6A8jWAtCp-caW9CPA.ttf fonts/Zen900.ttf
