---
name: phim-hoat-hinh-3d
description: Làm video dọc hoạt hình 3D kể chuyện kiểu "đầu tròn viền đen, đêm xanh đèn cam" bằng studio/ (Three.js + ffmpeg). Dùng khi người dùng muốn làm video, cảnh phim hoặc nhân vật mới theo phong cách này.
---
# Quy trình
Đọc `docs/phan-tich-video.md` trước: công thức chuyện, nhịp, màu.

1. **Kịch bản**: ~4,1 từ (âm tiết)/giây (90s ≈ 370 từ). Móc câu 3 điều phi lý trong 8s; mỗi chi tiết đáng sợ phải có lời giải; cú lật ở ~60%; chốt đảo nghĩa. Chuyện có thật thì kiểm chứng ngày, tên, con số từ nguồn trước khi lên hình.
2. **Giọng đọc trước, hình sau**: lấy mốc thời gian từ file giọng rồi mới đặt `dur` và `captions`. Soát chính tả phụ đề, ngắt theo cụm nghĩa.
3. **Bảng cảnh**: mỗi ý một cảnh, trung bình ~2,2s; đảo cỡ cảnh; mỗi cảnh một chuyển động máy.
4. **Dựng**: thêm file trong `studio/scenes/`, rồi chọn bằng biến `SCENE` (vd. `SCENE=con-do npm run -s build`). Mẫu đầy đủ 30 cảnh: `scenes/con-do.js`; mỗi cảnh khai báo `cap:[...]` thì phụ đề tự chia thời gian theo độ dài chữ.
   - `character({shirt,style:'spiky|cap|scarf',hat,beard})` rồi `userData.pose(t,{pose,mood,mouth,talk,walk,look,sweat,shake})`
   - pose: idle lamp panic wave think. mood: calm shock worry angry happy squint. mouth: flat smile sad wavy talk open scream teeth
   - bối cảnh: `MOODS.night|dawn`, sky water mud hut planks lamp sparks sun lights
5. **Kiểm tra ảnh tĩnh** ít nhất 5 thời điểm mỗi cảnh, xem ở cỡ lớn (rộng ≥ 370px/khung), rồi mới render. Một khung nhỏ mỗi cảnh không đủ để thấy lỗi tay, cổ, nón:
   ```
   cd studio && npm i && npm run still -- --still 0.8,3.2 --w 540 --h 960
   npm run render            # lần đầu tạo out/meta.json
   python3 audio.py giong.wav && npm run render   # cần numpy, scipy
   ```
   `node shots.mjs .6` in mốc của mọi cảnh để đưa vào `--still`. Không cần tiếng: thêm `--silent`. Phim dài: render chạy nền.
   Sông nước: `boat rope palm reeds mist bankY`; pose `pull`; style `pigtail long`.
# Bẫy đã gặp
- Sương (`mist`) phải nằm sau nhân vật, nếu không chân bị mờ như ma: tham số `mz` của `river`.
- Kim loại sát nguồn sáng bị cháy trắng: dùng `nenSang()` trong `world.js`. Áo trắng cạnh đèn cầm tay cũng cháy: chọn màu ngà, giảm `sang`.
- Sao và mặt trời đặt ở lớp 1 (`layers.set(1)`) thì nước không phản chiếu thành mảng vụn.
- Ba người đứng hàng: người trước nhỏ và thấp hơn, hai người sau lệch x khoảng ±0,9, để không ai che mặt ai.
- Trăng/mặt trời đặt giữa khung sẽ phản chiếu thành mảng trắng sau chân nhân vật: dời sang bên hoặc tắt.
- PointLight thật chỉ cho nhân vật chính (~1.5); quá mạnh là cháy mặt và bloom nhuộm cả trời. Đám đông chỉ dùng lửa + sprite.
- Cảnh toàn ban đêm cần thêm đèn phụ dọc đường, nếu không mặt đám đông đen kịt.
- Màu áo phải khác màu da, vì đèn cam kéo hai màu lại gần nhau.
- Mọi chuyển động là hàm của `t`, ngẫu nhiên dùng `rng(seed)`, để render song song không lệch khung.
- Không sao chép nhân vật, logo hay nhạc của kênh khác; học công thức, tự vẽ nhân vật.

## Nhân vật: dùng `nhanVat()`
Cảnh mới dùng `nhanVat()` và tủ đồ `TU_DO` trong `studio/src/nhan-vat.js` (tỉ lệ đo từ 22 mẫu, xem `docs/phan-tich-nhan-vat.md`), **không** dùng `character()` cũ: tay chân quá dày, chân quá ngắn. Đơn vị khác nhau: v3 lấy bề ngang đầu = 1, cao khoảng 2,57.
- `h.userData.pose(t, {...})` với t tính từ đầu cảnh; tuỳ chọn: pose, mood, mouth, level (độ mở miệng 0..1), walk, run, shake, look, sweat, blush, frozen, eye, seed.
- Đổi biểu cảm bằng cách đổi tham số tức thì, không nội suy; đặt ngay sau cái chớp mắt.
- Cầm đèn: `h.userData.hold.add(denTreo(true,seed))` (gốc toạ độ ở quai, đèn tự lắc theo tay). `lamp()` là đèn đặt đất, `denBan()` là đèn dầu để bàn; để đèn thật chiếu lên mặt, không tô sẵn sáng tối.
- Xem mẫu: `SCENE=bang-nhan-vat npm run build` rồi render.
- Thêm cho phim: `hair:'pigtail'`, `hatUp:true` (nón đội cao, thấy mắt), `blinkAt` (lệch nhịp chớp mắt cho đám đông), pose `reach`. Mẫu dùng trong cảnh đầy đủ: `scenes/con-do.js` (hệ số `U=.84` đổi sang đơn vị cảnh).
- Mặt dán ôm theo khối đầu, vai nằm trong thân, nên quay góc nào cũng được; không chỉnh `head.position.z` bằng tay nữa.
- `walk`/`run` là VẬN TỐC (đơn vị nhân vật/giây = tốc độ trong cảnh ÷ tỉ lệ nhân vật); đặt đúng thì chân không trượt. `step:0..1` là một bước đơn.
- Chuyển tư thế: `pose:'soi', from:'lamp', k:0..1`. Nắm vật thật: `hands:[V|null,V|null]` theo toạ độ thế giới (gọi `updateMatrixWorld` của vật trước). Kéo dây: xem hàm `keo`, `tren`, `cuon` trong `scenes/con-do.js`.
- Nón lá: `hat:'non'`, màu quai `quai`; `hatUp:false` là đội sụp che mắt. Vành phải chạm tóc, có bóng đổ trên trán, nếu không nón trông lơ lửng. Quai và chi tiết nhỏ dùng nét cùng tông, không dùng viền đen vì ở cỡ nhỏ chỉ còn thấy vệt đen.
- Sau khi sửa khớp, tư thế hay râu tóc: render `SCENE=soi-nhan-vat` (tư thế x 4 góc, chu kỳ chạy, trang phục) và `SCENE=soi-do-vat` (đèn, nón, đò, dây cỡ lớn) trước khi render phim. Lỗi kiểu này không thấy khi chỉ nhìn chính diện.
- Râu, ria, tóc mai (`beard:true`) là khối 3D có lọn; đổi màu bằng `beardColor`, `beardDark`.
- Giọng đọc: connector Speko, `voices_search` với language `vi`; xem giá và số dư trước, file trả về rất nhỏ tiếng nên phải tăng âm lượng.

## Ghép giọng đọc (Speko)
1. Giọng: gọi `voice_clones_list`; giọng nhân bản "Giọng kể chuyện" ghim `allowedProviders.tts=["cartesia"]`. Chỉ nhân bản khi chủ giọng đã đồng ý. Tạo giọng cần link công khai tới đoạn sạch 10–20 giây: để người dùng tự tải lên và chia sẻ, xong nhắc họ tắt.
2. Đọc theo đoạn truyện 6–8 cảnh liền mạch (không đọc từng câu rời), số viết thành chữ. Lưu vào `studio/out/giong/<A..>.wav`.
3. `audio_transcribe` với `word_timestamps` để lấy mốc và bắt chữ đọc sai; chữ nghi ngờ thì so thêm bộ chép lời thứ hai, sai thật thì đọc lại.
4. Ghi mốc vào `scenes/<phim>.cat.json`, chạy `python3 giong.py <phim>` → `out/audio.wav` + `scenes/<phim>.giong.json` (tự nới cảnh thiếu chỗ), rồi render lại vì phụ đề nằm trong hình.
- Dòng phụ đề đọc dưới ~0,35 giây thì gộp với dòng bên cạnh.
- So độ giống giọng bằng mô hình nhận dạng người nói sau khi lọc nhạc; so cao độ trên file còn nhạc cho kết quả sai.
- File giọng lưu ở `studio/kho-tieng/` (chủ kênh yêu cầu đưa lên git ngày 31/12/2026): thu xong tập mới thì nén FLAC thêm vào đó. Kho này công khai.

## Nhạc nền, nước, gió
- `python3 nen.py <phim>` tổng hợp cả ba từ `scenes/<phim>.nen.json` (hợp âm, nốt đàn tranh/sáo, trống theo số cảnh; mức nước và gió từng cảnh) → `out/am-thanh.wav`. Không dùng mẫu thu sẵn nên không vướng bản quyền. Cảnh `12.05` = cảnh 12, giây 0,5.
- Chỉ đổi âm thanh thì không render lại hình: `ffmpeg -i phim.mp4 -i out/am-thanh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k ...`.
- Đo LUFS ở dạng 2 kênh (giọng mono trải ra 2 loa to thêm 3 dB). Mốc: cả bản -14, nền tự lùi 4–5 dB khi có lời, giọng hơn nền ≥ 10 dB trong dải 300–3400 Hz.
- Hồi hộp dồn trống tới cú lật, cắt nhạc khoảng nửa giây ngay trước "Khoan đã", sau đó chuyển sang hợp âm trưởng.

## Kịch bản và góc máy
- Viết `docs/kich-ban-<phim>.md` trước (mẫu: `docs/kich-ban-con-do.md`): mỗi cảnh có lời đọc, hình ảnh, góc máy. Soát lỗ hổng truyện: ai làm gì, vì sao giấu, kết quả có được cho xem không, một đồ vật nhỏ nối đầu với cuối.
- Dùng `may()` (điểm đầu → điểm cuối, có `fov`, `nghieng`, `tay`, `net`, `mo`) và `vong()` (đi vòng quanh tâm) trong `scenes/con-do.js`. Hai cảnh liền nhau phải khác cỡ hoặc khác hướng; góc máy có lý do: thấp và nghiêng khi sợ, thẳng và êm sau cú lật, lặp góc để gợi nhớ.
- Xoá phông bật bằng `net:1` ở cảnh. Vật không ghi độ sâu (trời, sao) phải `depthWrite:false`, nếu không sao nhoè thành bông hoa. Toàn cảnh xa thì giảm `mo` về .3–.4.
- Trăng, mặt trời bọc bằng `khongBong()` để nước không phản chiếu thành mảng lem.
- Máy đi vòng làm nhân vật che mặt nhau: giữ góc trong khoảng ±0,1 rad khi có ba người đứng hàng ngang. Phụ đề ở 66% chiều cao, đừng để mặt rơi vào đó.
- Chèn cảnh thì phải đánh số lại `cat.json` và mọi chỉ số trong `nen.json`, rồi render lại cả phim.
- Cõng người: `cong(h)` + tư thế `KHOM()`. Tay chân mặc định quá mảnh và ngắn nên không ôm được; `cong()` ẩn chúng đi và dựng tay chân riêng (`ong`, `cuc`, `gau`) gắn theo thân (`bob`) người cõng: đùi kẹp ngang hông, gối đưa ra trước, cẳng chân buông, tay ôm chồng trước ngực, bàn tay người cõng móc dưới khoeo. Soi 8 góc bằng `scenes/soi-cong.js`, nhớ xem cả từ sau lưng.
- Loé trắng một khung: do một điểm phản sáng vô hạn/NaN bị bloom phóng to; `A()` trong lớp `Mo` (cảnh có `net:1`) đã chặn trần 12. Sau khi render cả phim, luôn so từng khung với khung kế, kể cả khung đầu và cuối mỗi cảnh.

## Giọng có điểm nhấn
- Dùng `cartesia:sonic-3.6` (ghim trong `constraints.allowedProviders.tts`) và chèn thẻ ngay trong `text`: `<emotion value="scared"/>` (mysterious, excited, sad, surprised, affectionate, determined, calm, proud...), `<speed ratio="0.92"/>`, `<volume ratio="1.5"/>`, `<break time="800ms"/>`. Thẻ không bị đọc thành tiếng nhưng có tính tiền theo ký tự. Dấu "..." trước từ khoá tạo quãng nín, "!" làm câu vút lên.
- Đặt `<break time="800ms"/>` giữa hai cảnh để cắt sạch. Chép lời bằng hai máy (có và không có `word_timestamps`) vì mỗi máy nghe sai kiểu khác nhau; chỉ thu lại câu mà cả hai cùng sai.
- `cat.json`: phần tử thứ tư là dB nhấn từng dòng (+1 đến +3 cho từ khoá). `giong.py` tự nâng cụm bị nhỏ và chừa `HOI` giây lấy hơi. Không đẩy to rồi chặn trần: chỗ nhấn sẽ bị san phẳng.
- Hành động khớp lời: `(t,k,m)=>` với `m[i]` = giây bắt đầu dòng phụ đề i, đừng ghi mốc giây cố định.

## Làm phim mới (bài học từ tập 2, 3)
- Trình tự: `scenes/<phim>.js` + `.cat.json` → `giong.py` → `.nen.json` → `nen.py` → `SCENE=<phim> npm run -s build` → `node render.mjs --silent --jobs 4 --dir out/frames-x --out out/x-hinh.mp4` (chạy nền, khoảng 13 phút cho 2 phút phim) → ghép tiếng → `python3 soat.py <phim> <video>` (số khung, độ to, khung đen, khung lạc, tấm 3 khung mỗi cảnh).
- `out/audio.wav` và `out/am-thanh.wav` bị ghi đè mỗi lần chạy: chép ra tên riêng từng phim. Không build trong lúc đang render phim khác.
- Dùng lại: lớp học, bảng, thư (`scenes/nha-hoang.js`); mood buổi sáng, tre, cầu, trường, nạng, vết bùn (`scenes/di-tre.js`); mood chiều tà, bữa cơm, ghế, lu, bụi chuối, khăn rằn (`scenes/chen-com.js`).
- Vật dán lên người bằng raycast (`dinh`): bỏ qua vật đã dán trước đó, nếu không thang đo dẹt của nó phóng to vật sau thành mảng che kín hình.
- `nen.json` có thêm: `de` (dế), `chim`, `trongto` (trống trường), `soat` (lá tre), `sap` (cửa sập), `lop` (lớp tiếng thu sẵn), `cop` (chén gõ bàn), `ket` (cửa kẽo kẹt, ghế kéo lê: [vị trí, dài, tần số đầu, cuối, mức]).
- Ảnh bìa: `scenes/<phim>-bia.js` + `node bia.mjs nen.jpg ra.png phim "dòng 1|dòng 2"`.
- **Chân nhân vật**: trước khi render chạy `node soat-chan.mjs <phim>`: đo bàn chân lún, hở hay bị gò đất che ở 4 thời điểm mỗi cảnh. Chỉ bỏ qua cảnh nằm giường, rơi xuống nước, bóng trên vách.
- Ngồi: đặt gốc nhân vật thấp hơn sàn `D*scale*U` và gán `h.userData.ngoi=D` (gối tự gập, bàn chân đúng mặt sàn), kèm ghế; xem `ngoi()` trong `scenes/nha-hoang.js`. Không dìm nhân vật đứng xuống sàn.

## Chủ đề và không khí (yêu cầu của chủ kênh)
- Đừng mặc định mở đầu u ám. Tập 5 trở đi: mở bằng việc vui, lạ hoặc buồn cười, đêm vẫn phải sáng và nhiều màu.
- Từ tập 6: tự chọn chủ đề, KHÔNG theo khuôn "tưởng ma, hoá ra người tốt". Đổi cả thể loại, bối cảnh và cách kể, nhưng chất lượng phải bằng hoặc hơn tập trước.
- Có sẵn cho cảnh vui trong `scenes/khoanh-do.js`: `hoi` (sân đêm hội có đèn lồng), `denDay`, `phao` (pháo hoa), `giayMau`, `dayCo`, `banhKem`, `mayNghi` (bóng nghĩ có hình vẽ), `no` (chữ nổ kiểu truyện tranh), `lich` (lịch bloc lật tờ, tự khoanh đỏ), `kinhLup`, `phong` (buồng gỗ ngày/đêm, cửa và cửa sổ), `nhaCua` (nhà có cửa mở được), `ong`/`tui` (ông Năm đưa thư).
- `nen.json` có thêm: `nhun` (đệm nhún nhảy: [từ, tới, hợp âm "F2,A3,C4,F4 ...", nhịp, mức]), `phao`, `go` (gõ cửa), `po` (bóng nghĩ bật ra), `chuong` (lấp lánh).
- Cảnh trong nhà có đèn cách mặt dưới 1,5 đơn vị rất dễ cháy sáng: giữ cường độ dưới 3 và `bloom` dưới .08.
- Tiệc và cao trào trong `scenes/khoanh-do.js`: `tiec` (dãy bàn dài cả xóm ngồi ăn), món `ga`, `dui`, `dua`, `che`, `ly`; `chuTo` (hai dòng chữ to bật nảy), `chuPhao` (pháo hoa xếp thành chữ hoặc số).
- Vật cầm trên tay phải thấy rõ khi xem trên điện thoại: đừng giơ ra sau hay lên quá đầu nhân vật (đầu to che hết, tay lại ngắn), ôm trước ngực bằng `om()`.
- Nhiều đèn gần đồ sứ trắng, tóc bạc rất dễ cháy sáng: cảnh bàn tiệc giữ đèn dưới 6 và `bloom` dưới .08.
- Kết phim bằng một câu cao trào: người kể hô trước, cả xóm hô theo (`dongthanh.py`, `lop` trong `nen.json`).
- Chữ viết HOA toàn bộ trong lời gửi Speko dễ bị đọc sai: viết thường, nhấn bằng "!" và cảm xúc vui, không dùng thẻ volume lớn (xem "Giọng v2").
- Google Drive qua kết nối này chỉ nhận file dưới 7 MB: nén bản nhẹ bằng x265 hai lượt (khoảng 6,5 MB), bản gốc để người dùng tự tải lên.
- **Kho cảnh chợ và hành động** `src/cho.js` (xem nhanh bằng `scenes/soi-cho.js`): vịt mẹ `vit`, vịt con `vitCon`, trứng nở `trungNo`, sạp hàng `sap`, cả cái chợ `cho`, cổng `cong`, loa `loa`, lồng `long`, lưới `luoi`, bụi mù `bui`/`vongBui`, lông bay `longVu`.
- **Lớp vẽ 2D từng cảnh**: thêm `ve(x,o){…}` cạnh `build` (`o` = W, H, u, t, k, m, T, cam), vẽ dưới phụ đề. Có sẵn trong `src/cho.js`: `bangTiSo`, `theTen` (thẻ tên), `nhan` (nhãn nổ "HỤT!"), `chuLon`, `vach` (vạch tốc độ), `quayCham`, `khoanh`. Nhãn nổ phải nằm ở góc, đừng đè mặt nhân vật.
- `nen.json` có thêm tiếng hành động: `coi` (còi: [mốc, dài, mức]), `cap` (vịt kêu: [mốc, mức, cao độ]; vịt con cao độ 2,3–2,6), `bop` (va bẹp), `reng` (thắng két), `vut` (vật bay vụt), `vanh` (chũm choẹ), `phin` (lò xo hụt).
- Cảnh hài: để 1–2 giây im lặng sau mỗi pha hụt cho người xem kịp cười; luôn cho thấy hậu quả ở cảnh sau (cà chua, trứng, bùn còn dính trên người).

## Cảnh trên trời, chuỗi người, bản đồ nhìn từ trên cao (tập 7)
- `src/troi.js`: `troi` (bầu trời không mặt đất), `dieu` (diều có mặt, đổi biểu cảm bằng `userData.mat('vui'|'lo'|'so'|'ngu')`), `chuoi` (người sau nắm cổ chân người trước, không hở khớp), `conCo`, `dayMay`, `cayRom`, `laRoi`, `dongLa`, dù tự chế, `xomTren({hinh:'la'|'dep'})`, `doCao`, `tia`. Soi bằng `scenes/soi-troi.js`.
- Tay treo lủng lẳng: `pose(t,{dai:2.3,tayThan:[…],chanThan:[…],dc:1.1})`. Chuỗi người kéo từ đất lên: cho gốc chuỗi đi lên đúng bằng `userData.buoc` của từng người thì người kế tiếp luôn đứng đúng mặt đất lúc nắm chân.
- Người nằm ngửa giữa trời nhìn từ trên xuống: xoay nhóm `rotation.x=-π/2`, máy đặt lệch một chút trên trục z để `lookAt` không bị lật.
- Nhấn một phần của bản đồ: `vet(x,o,điểm3D,k)` vẽ nét sáng chạy theo đường đã chiếu ra màn hình.
- `bui(sc,n)` tạo ra mà không gọi mỗi khung thì các cụm bụi hiện nguyên cỡ ở gốc toạ độ: đừng tạo nếu không dùng.

## Máy quay v2 (từ tập 8, chủ kênh yêu cầu nâng cấp lớn góc quay)
- Mỗi cảnh phải có một **ý đồ máy** riêng, viết ra trước khi dựng. Đừng lặp lại kiểu tiến chậm ngang tầm mắt; hai cảnh liền nhau khác cỡ khung và khác độ cao máy.
- `src/may-quay.js`: `quay(c,[[giây,[vị trí],[điểm nhìn],{f,r,n,mo}],…],{bay,dau,cuoi,tay,rung})` đường bay theo mốc (`bay:1` lượn mềm, `r` nghiêng khung, `n` điểm lấy nét để kéo nét giữa hai người); `(t,{dp:[0,0,Z]})` để bám người chạy; `vongQuanh`, `vertigo` (dolly-zoom), `xoayCho` (đứng một chỗ quất máy), `beGio` (chậm, đứng hình), `nangTheo` (bóng nắng đi theo người chạy), `datMay` (đặt tay).
- `film.nhoe='auto'`: máy tự đo khung hình trôi bao nhiêu để nhoè chuyển động, chỗ cắt thì không nhoè. Cảnh có người quay hay chạy nhanh thì thêm `nhoe:nhoe([từ,đến,số lát])`.
- Lia vút nối cảnh: cuối cảnh trước và đầu cảnh sau cùng quất về một hướng trong khoảng 0,18 giây, đặt `cuoi:1`.
- Hay hỏng: máy bay vòng xuyên qua người đi sau đoàn (bán kính từ 5 trở lên, cao trên 2), đầu người đứng gần che mất người nói, cận mặt cắt mất đỉnh đầu, phụ đề (66% chiều cao) đè lên thứ cần đọc.
- `src/tin-don.js`: `muoi` (con muỗi diễn được), `muiSung`, `saoDo`, `noiChe`, `khoi`, `rao`, `duongLang` (phố làng dài hai bên nhà), `chao`, `choi`, `ech`, `khucGo`, `kien`, và lớp 2D `bong` (bong bóng thoại có hình), `hamSau` (hàm cá sấu chuyển cảnh). Soi bằng `scenes/soi-tin-don.js`.
- `nen.json` có thêm: `vo` (muỗi vo ve, chạy theo loa trái phải), `ech`, `buoc` (cả đám chạy rầm rập). `ghep-tiep.py`: ghép tiếng cả xóm từ hai giọng rời.

## Giọng v2: to nhỏ thật sự (từ tập 9, chủ kênh yêu cầu nâng cấp lớn phần giọng)
- **Thu:** câu la phải là tiếng GỌI thoải mái, vui, mở miệng: `<emotion value="happy"/>` hoặc `excited`, `<speed ratio="0.6–0.95"/>`, KHÔNG dùng `angry` và KHÔNG dùng thẻ `<volume>` trên 1. Chủ kênh đã chê hai lần: "angry" + volume 2 làm giọng vọt lên 300–370 Hz (bình thường 125 Hz), nghe như người mất giọng cố hét. Giọng nam người kể nên giữ dưới khoảng 280 Hz; các câu gọi cao, dài thì dùng giọng nữ Linh `935a9060-…` (HNR 20–25 dB). To là do mức âm lượng và do chỗ xung quanh nhỏ, không phải do gồng. Câu thầm: `mysterious` + `<volume ratio="0.5"/>`. Chừa `<break>` từ 800ms.
- **Kéo dài và đổi cao độ vừa phải:** ưu tiên ≤ 1,8 lần (tối đa 2,4) và trong khoảng ±3 nửa cung. "Á" nghe chói, dùng "Ớ".
- **Tiếng vịt:** `python3 vit.py <file> <từ> <đến>` biến một tiếng "quạc" đọc bằng Speko thành tiếng vịt rõ chữ (`out/giong/CAP.wav`), bật bằng `capto` trong `nen.json` (≈0,88 là to hơn lời kể 5 dB). Mỏ vịt mở đúng từng tiếng. Vịt kêu "QUẠC!", không phải "cạp" (chủ kênh dặn).
- **Tiếng hét cao trào:** `python3 het.py <phim>` đọc `scenes/<phim>.het.json`: kéo dài nguyên âm, nén êm, sáng tiếng, tiếng dội, giọng loa tay (cần `pip install praat-parselmouth`).
- **Giữ giọng TRONG (chủ kênh đã chê bản đầu nghe như khàn, mất giọng).** Tuyệt đối không: bóp méo (`tanh`), chồng thêm lớp lệch cao độ hay hạ quãng tám, kéo dài bằng `rubberband`, để tiếng dội hay tiếng gió xì đè lên lúc đang hét. Làm to bằng `giong_sach.py`: PSOLA để kéo dài, nén chậm, nâng nhẹ 3 kHz và 7 kHz, gọt phụ âm bật, chặn đỉnh nhìn trước. Kiểm bằng Praat: câu hét phải có HNR ≥ 10 dB và shimmer ≤ 7%, ngang tiếng thu gốc (bản khàn đo được 3,4 dB và 19%).
- **Mức to từng cụm** trong `cat.json`, viết chữ thay cho số dB: `t` thầm, `nhe`, `k` kể, `n` nhấn, `h` la, `H` HÉT, `g` giữ nguyên tiếng đã qua `het.py`. Hét phải hơn kể khoảng 10 dB. Muốn hét nghe to thì xung quanh phải nhỏ: trước cú hét lớn nhất để các câu thầm rồi khoảng 1 giây im hẳn.
- `nen.json` thêm `"giong": -1.6` (giữ nguyên to nhỏ, không cào bằng), `bum` (dội trầm, nổ), `thoi` (gió thốc theo tiếng hét), `utai` (ù tai). Tắt nhạc (`lang`) trong lúc hét.
- `giong.py` ra thêm `scenes/<phim>.mieng.json` = độ to thật của giọng. Trong cảnh dùng `ml(t)` để mở miệng, rung máy, đẩy kim máy đo, phóng chữ, nên hình luôn khớp tiếng.
- Phụ đề: `^câu` = la (to, vàng, rung), `~câu` = thầm (nhỏ, xanh nhạt), `*câu` = ẩn vì cảnh tự vẽ chữ khổng lồ bằng `chuHet`.
- `src/hoi-la.js`: `mayDo`, `songAm`, `loaTay`, `bucQua`, `ca`, `gaTrong`, `quaDua`, `buong`, `matTrang`, `cayDa`, `vuTru`, `nui`, và lớp 2D `chuHet`, `vongSong`, `cotDo`, `uTai`. Soi bằng `scenes/soi-hoi-la.js`.
- Hay hỏng: máy lùi nhanh xuyên qua đầu người đang bay (chừa trống giữa đường), chữ khổng lồ đè lên mặt người đang hét, phụ đề đè lên miệng ở cảnh cận mặt.

## Engine v3, nhiều giọng, làng mới (từ tập 10, chủ kênh yêu cầu nâng cấp mọi mặt)
- Bật bằng `film={v3:1, ten, shots}`; phim cũ không đổi. Thêm bóng tiếp xúc, nhoè chuyển động thật theo máy quay, chỉnh màu cuối, phụ đề chạy từng chữ. Render 1080x1920: `node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-x --out …` (khoảng 100–140 khung/phút).
- Tuỳ chọn cảnh: `bam:1` = giữ nhân vật ở mặt nét khỏi bị nhoè khi máy chạy theo (cảnh rượt đuổi, bay vòng), `pd` = độ cao phụ đề (mặc định .735; cận mặt dùng .80–.87), `khe:0` tắt bóng tiếp xúc, `mau` = độ đậm chỉnh màu.
- **Nhiều giọng:** `python3 giong_vai.py <phim>` đọc `scenes/<phim>.loi.json` (vai, lời, file, từ, đến, mức, nghỉ). Ra `giong.json` có `loi` (mốc từng chữ), `mieng.json`, `out/audio.wav`. Trong cảnh: `N(h,t,'T',{…})` để đúng người mở miệng đúng lúc. `film.ten(r,shot,cap)` trả tên và màu chữ của người nói.
- **Làng:** `src/lang-que.js` → `lang(sc,{m:SANG|TRUA|CHIEU, duong, song, cay, nha, bui, hoa, …})`. Gọi `vienSang()` một lần đầu file phim. Nhân vật chạy xa thì gọi `S.theo(x,z)` để bóng nắng đi theo.
- **Đạo cụ:** `src/doi-nguoi.js`: `duaThan`, `hon`, `vet`, `saoChoang`, `oc`, `gayTre`, `xichDu`, `muong`, `toe`, `tuaLai`, `no`.
- Hai người đứng cạnh nhau (x ±.45) ở khung 9:16 cần khoảng cách máy ≥ 5,2 với fov 34; gần hơn là mất mặt một người.
- Hay hỏng: `chen(1)` là chén CƠM (chè phải dùng `chen(0)` rồi đổ chè); `vt` của tập 6 ngậm cọng rơm, tập khác dùng `C.vit({})`; `Points` không có `map` sẽ ra hạt vuông ở 1080p.

## Thế giới tí hon (từ tập 11)
- `src/ti-hon.js`: `kien` (kiến diễn được, `UT` đội nón lá, `DAN` cả bầy), `hatCom` (hạt cơm có mặt), `gaCon` (gà con khổng lồ: `toi` bóng đen, `ha` há mỏ, `do` đỏ mặt, `phong` phun lửa), `ot`, `giot`, `coBaLa`, `rungCo`, `datGan` (đất nhìn sát, trả về `theo` để nắng đi theo), `dua` (đũa khổng lồ), `banTay` (bàn tay búng), `hang` + `nam` (tổ kiến, nấm phát sáng). Soi bằng `scenes/soi-ti-hon.js`.
- Làm cho nhân vật trông tí hon: máy sát đất, tiền cảnh to và mờ, đi kèm một vật ai cũng biết cỡ (trái ớt, chén cơm, chiếu, cây chổi).
- `lang({trong:[x0,x1,z0,z1]})`: chừa một ô không mọc cỏ, dùng chỗ trải chiếu.
- Mắt gắn lên khối cong: vành mắt là hình xuyến, tròng là khối dẹt đặt đúng mặt cong và nghiêng theo; hai quả cầu chạm nhau sẽ ra viền răng cưa.
- `giong_vai.py` có thêm vai: `U` kiến Út, `C` cả bầy kiến, `G` bà Tư khổng lồ, `X` Tèo khổng lồ (hạ giọng .70).
- Trong nhà hay trong hang có vật sáng màu gần đèn: đèn dưới 1, `bloom` dưới .05, kẻo trắng xoá.
- Lồng tiếng động trùng chữ đầu câu dễ che lời: chạy `lan.py`, tiếng va lớn nên rơi trước lời khoảng 0,2 giây hoặc giảm còn một nửa.

## Vòng lặp thời gian, lịch biết diễn (tập 12)
- `src/de-mai.js` (soi bằng `scenes/soi-de-mai.js`): `toNguoi` (tờ lịch có tay chân, mặt), `lichTreo` (lật tờ `nang`, rơi `roi`, mặt tờ sau `sau`), `voChuoi`, `chuoi`, `mua` (mưa), `dot` (giọt dột), `xo`, `canCau`/`phaoCau`/`dayCau`, `vong` (võng), `kinhMat`, `maiLa` (mái vá dần `va(k)`), `vachDem` (vách vạch nét), `giuong` + `nam` (nằm ngửa trên giường), mood đêm `DEM`, bình minh `RANG`.
- Hàm dựng cảnh dùng lại được trong `scenes/de-mai.js`: `te`/`TE` (té ngửa vì vỏ chuối), `demSo` (bảng đếm lần), `cauVan` + `ngoiMep` + `camCan` (ngồi mép cầu câu cá), `buongNgu`, `phongCho`, `loMai` (nhìn xuống qua lỗ mái), `cuaSang` (cửa sổ sáng đèn), `canhTe`.
- Lặp ngày: dùng đúng một bối cảnh cố định `XOM(m)` và lặp y nguyên góc máy, chỉ đổi biểu cảm một người; người xem tự nhận ra.
- Đêm: `DEM` phải có đèn chính rọi từ phía máy (`nang` z dương) và `ground` sáng, nếu không mặt đen kịt.
- Cú máy dài đi trước nhân vật: máy đi ngang từng người TRƯỚC nhân vật khoảng 3 giây, nhớ né sang bên kia đúng lúc đó, nếu không ống kính chui vào đầu người ta.
- `song:[nx,nz,d]` không nhận d âm (lỗi shader). `quay` khoá `n` là điểm 3D, không phải số.
- Cần câu nghiêng ra ngoài (`camCan(…, s)` với s=±1), nếu không cần và dây chắn ngang mặt.
- `nen.json`: `capto` là MỘT SỐ (độ to chung), mốc nằm trong `cap`; mưa thu sẵn đặt bằng `lop` khoảng -34 dB.
- Chạy nhạc mới phải chép `out/audio.wav` đúng của phim đó trước.

## Đồ hoạ v4 và chợ nổi (từ tập 13, chủ kênh yêu cầu "đạo diễn khó tính")
- Bật bằng `film={v3:1, v4:1, …}` (`src/ve4.js`). Có: viền đậm nhạt theo màu vật, vân vải, cổ áo, nút, viền tay áo, mắt có tròng và ánh sáng, bóng đổ mềm, sáng viền. Phim cũ không đổi. Render khoảng 75 khung/phút (chậm gấp đôi v3): phim 3 phút mất khoảng 70 phút.
- **Tóc Tèo** (chủ kênh chê kiểu gai "nhìn kì"): lọn mềm ôm đầu, mái xéo, một chỏm nhỏ trên đỉnh (`lonToc`, `om:1`). Không quay lại kiểu gai nhọn.
- **Giọng kể chuyện gốc KHÔNG được thay** (chủ kênh dặn). Trước khi ghép tiếng, so giọng mới thu với `giong-goc.wav`: mốc đạt là ≥ .90.
- `src/nuoc4.js`: `nuoc4` (nước phản chiếu, bọt quanh ghe), `troi4`. `src/cho-noi.js`: `choNoi`, `ghe`, `gheSau`, `xuong`, `thau`, `xeDap`, `toHu`, `xapTien`, `bien`, `vachDo`, `laBeo`. Soi bằng `scenes/soi-v4.js`, `scenes/soi-cho-noi.js`. Các hàm dàn cảnh dùng lại được nằm ở đầu `scenes/cho-noi.js` (`CHO, GS, HUT, SEVEN, nguOng, wp`).
- Dàn cảnh trên ghe: xoay ghe nằm ngang khung hình (`ry` 1,15–1,3) rồi xếp người dọc theo ghe. Máy đặt trước mũi ghe thì mũi và cây sào che mặt người.
- Vai mới trong `giong_vai.py`: `Y` (cô Bảy).

## Không để dính nhau, mở đầu giữ chân (từ tập 13, 14)
- **Trước mỗi lần render** chạy cả hai: `node soat-dinh.mjs <phim>` (đầu, tay, thân cắm vô nhau hay vô đồ vật, mặt bị che) và `node soat-chan.mjs <phim>`. Chủ kênh đã chê tập 13 "dính vô nhau". Máy dò KHÔNG thấy tay thọc vô nồi, thau, rổ đứng sát người: tự soi các cảnh đó ở cỡ lớn.
- Vật giơ cao hay ôm trước ngực phải cách đầu và thân một khoảng (hàm `ne()` trong `scenes/cho-noi.js`); hai người ôm nhau, đập tay thì đứng cách ít nhất một bề ngang đầu; mui ghe, vòm cửa phải cao hơn đỉnh tóc.
- Khung 9:16: nửa bề ngang nhìn thấy = khoảng cách × tan(fov/2) × 0,5625. Tính trước để không cắt mất người.
- **Mở đầu:** giây 0 đã có chuyện phi lý đang xảy ra, có dòng chữ móc to; trong 16 giây đầu phải có nhiệm vụ, đồng hồ đếm ngược, cái giá phải trả và một câu hỏi chưa trả lời. Giữa phim thêm một trò cho người xem (đố tìm, đếm 3-2-1); cuối phim nói thẳng với người xem.
- Cảnh đã có chữ to (`chuHet`, `chu`) thì ẩn phụ đề trùng bằng `*câu`.
- `src/cai-bong.js`: `bongNguoi` (cái bóng diễn được: `k` 0 nằm bẹp → 1 đứng thẳng, `L` hướng ngã, `s` cỡ, `mat` biểu cảm, `a` độ đậm), `daTo` (cây đa), `diaBanh`, `luBe`, `tuongNha`, `hinhVe`. Bóng nằm nên ngã RA XA máy (L có z âm) thì mới thấy mặt.
- `nen.json`: `nuoc` để `.01` khi không có nước (số 0 làm hỏng bản trộn); có `de` thì thêm `muc.de`.

## Tập 16: remote, bong bóng chữ, tua ngược
- `src/remote.js`: `remote` (4 nút + nút đỏ có nắp, màn hình pin), `osd` (nhãn DỪNG/TUA…), `dungHinh`, `pinTo`, `bang` (vạch băng từ), `goi`, `quatMo`, `vuongLa`, `dauVit`, `bangChu`.
- Nhiều bong bóng chữ nổ cùng lúc: tự kẹp trong khung và ẩn cái nhỏ khi chạm nhau (`quacChu` trong `scenes/remote.js`), đừng đặt tay từng cái.
- `tua-nguoc.py`: ghép cảnh cuối tua ngược cả phim về đúng khung đầu để TikTok lặp liền mạch. Chạy SAU khi render, phải cất khung gốc của cảnh cuối trước vì nó ghi đè.
- Đừng để phụ đề đè lên thứ đang được nhắc tới (nút đỏ, chữ trên remote): xem lại `pd` và điểm nhìn của máy ở cảnh cận.

## Tập 17: CHUẨN ĐỒ HOẠ BẮT BUỘC từ nay (chủ kênh chê các tập sau xuống cấp so với tập 1)
- Trước khi dựng tập mới, mở phim tập 1 ra đối chiếu: nước soi bóng, đất ướt loáng, tương phản sáng tối mạnh, thớ gỗ và sợi dây thấy rõ, có chiều sâu. Không cần giống y, nhưng không được kém hơn. Không quay lại sửa các tập cũ.
- `src/nuoc-that.js`: `cotMua` (mưa trong suốt, giọt bắn, vũng nước soi bóng; `dat:1` = mưa cả sân), `matNuoc` (kieu 0 vũng, 1 đất ướt loang, 2 sông), `vatGiot` (giọt nước khúc xạ), `uotNguoi`. Đừng vẽ mưa bằng que nhựa, vũng nước bằng miếng phẳng tô màu.
- `chatLieu(sc,uot)` trong `scenes/may-con.js`: thớ gỗ cho ván (define `GO4`), đất gồ ghề (`DAT4`), sỏi lề đường. Ở `ve4.js`, phim cũ không đổi.
- Mỗi đoạn truyện một thứ ánh sáng: `SG`, `TR`, `KHO_` (hạn), `KHO2` (chiều xiên), `MUA_` (mưa), `TOI_` (chạng vạng) + `luaHat` (lửa bếp hắt), `DEM2` + đèn bão `lamp`. Đừng để cả phim một màu nắng phẳng.
- Đổi bối cảnh: truyền `G2`, `G3` cho `SAN/HAN/XOM` để không lặp lại hai cái chòi ở mọi cảnh.
- Hay hỏng: trời tím ngả đỏ khi mặt trời cam gặp nền tím (giữ trời xanh, chỉ để cam ở chân trời); đèn lửa quá đỏ làm da đỏ gạch (dùng `#ffa04e`); mưa sát ống kính thành vệt dày (đã tự mờ khi z<3,4); lớp mưa thu sẵn trong `lop` để khoảng -29 đến -35, để -13 là lấn hết lời kể.

## Kho cảnh nước và đêm hoa đăng (phim demo "Chiếc thuyền giấy")
- `src/thuyen-giay.js`: suối `SUOI`, nước xiết `nuocXiet` (vật nổi đọc độ cao bằng `songY`), `thac` + `vach`, `duoiNuoc`, `hoaDang`, hồ sen `dam`, `toGiay` gấp từng nếp. Mẫu dùng: `scenes/thuyen-giay.js`.
- Vật trong suốt nằm trên mặt nước phải `renderOrder` từ 4 trở lên, nếu không mặt nước (2) vẽ đè lên và nó biến mất.
- Khối đá lấy từ `IcosahedronGeometry` phải `mergeVertices` rồi mới tính pháp tuyến, nếu không lộ mặt phẳng đa giác.
- Vật cầm sát bụng: chạy `soat-dinh.mjs` trước khi render, nó bắt được bàn, thuyền, cuống lá đâm vào người.
- Phim không lời: `giong.json` chỉ cần `dur`, `out/audio.wav` là im lặng, rồi chuẩn âm lượng bằng `loudnorm`.

## Soi chuyển động (bài học bản 2 "Chiếc thuyền giấy", chủ kênh chê lỗi hoạt ảnh)
- Ảnh tĩnh đẹp vẫn giấu lỗi cử động. Sau khi render, soi từng cảnh bằng dãy khung liền nhau: `python3 cong-cu/soi-dong.py out/frames-x <khung đầu> <bước 6–13> 12 6 316 out/s.jpg`. Hai bộ `soat-dinh`, `soat-chan` không bắt được tay cầm hụt hay tư thế giật.
- **Tay phải chạm thứ nó làm chuyển động.** Dùng `tayMoc(h,t,[[giây,trái,phải],…])` trong `src/thuyen-giay.js`: mỗi mốc là điểm trên vật (hàm theo t), toạ độ thân `[x,y,z]` hoặc toạ độ cảnh; tay lướt êm giữa các mốc. Không đổi `tayThan`/`hands` đột ngột. Tay ngắn quá thì `dai:1.1–1.55`.
- Vật rơi khỏi tay chỉ được rời tay SAU khi chạm chỗ mới (thuyền chạm nước rồi mới buông).
- Nhảy, rơi, đáp: lấy đà (nén) → giãn → bẹp → nảy tắt dần bằng `nen(v,s)`; chân đạp lệch nhịp bằng `dapChan`.
- Thuyền trên nước chảy: `vienBot` ôm mép nước; rơi xuống nước: `vuongMien` + `toe` + `cotBot`. Máy bám sát vật đang rơi, nếu không vật bị bóng ma vì nhoè.
- `nuocXiet` đặt trên cao phải truyền `cao` (độ cao mặt nước), nếu không nước trắng xoá. Vệt tím lạ trên nước là bóng khe của vật chìm: đặt `khe:0` cho cảnh đó.

## Tập 18: sông cạn, tường nước, kèn (`src/cai-nut.js`)
- `Q.long` (lòng sông cạn, `cao(x,z)` cho mặt bùn, `theo(x,z)` cho bóng nắng đi theo), `mucNuoc` (mặt sông hạ/dâng bằng `position.y`), `tuong` (tường nước ập tới, `userData.set(t)`), `xoay` (nước xoáy), `xich` (xích mắc theo điểm), `nut`, `kinhLan` (kính lặn), `danCa`, `khoDo`, `thanhNang` (thanh mặt trời đếm giờ), `cuon` (cả khung hình xoáy vô lỗ).
- Kính đeo: dây chỉ chạy sau đầu, không được vắt ngang mặt kính (chủ kênh đã bắt lỗi). Soi ở 4 góc bằng `scenes/soi-kinh.js`.
- Phim lặp liền mạch: cảnh cuối dựng lại đúng cảnh 1, cho thời gian chạy lùi về 0 (`t - dur`), máy đứng ở vị trí giây 0.
- `nen.json` có thêm: `ken` (harmonica: "G4:.7 C5:2 -"), `hut` (ống cống rút cạn), `gam` (tường nước gầm), `keng` (xích sắt), `tong` (giọt rơi), `bot` (bọt khí).
- Hoàng hôn: màu mây và sương quá cam làm cả khung bệt một màu; giữ đèn trời ngả tím lạnh và cho nắng chính ở phía trước mặt nhân vật.
- Hạt, bọt khí, vòng gợn tạo ra mà không gọi mỗi khung sẽ hiện nguyên cỡ ở gốc toạ độ thành khối trắng: đừng tạo nếu không dùng.
- Ảnh bìa lấy thẳng cảnh trong phim: `film.shots[i].build(...)` rồi đặt lại máy, xem `scenes/cai-nut-bia.js`.
- Lớp phủ màu 2D trong `ve` kiểu `multiply` chỉ để dưới .15: đậm hơn là cả cảnh đỏ quạch, chìm mặt nhân vật (cú nhảy ở cảnh 39 từng bị). So cảnh trong phim với ảnh bìa lấy từ cùng cảnh để phát hiện.
- Nhãn nổ `sfx`: tâm và cỡ phải chừa nửa bề ngang ngôi sao (khoảng 1,3 lần cỡ chữ x số chữ / 2) trong khung 720, nếu không bị cắt mép.
- Người cắm mặt, kính đội trên trán: nhìn từ trên xuống trông như cái miệng há; giữ góc đầu để thấy mắt mũi.

## Trăng, vũ trụ, xóm nhìn từ trên cao (tập 19)
- `src/can-trang.js`: `trang(R,{dat,nhat,nong})` là khối cắn được thật (`userData.set([[x,y,z,r]…])`, `lat(độ dày, hướng)` cho trăng khuyết; `nong:1` thành mặt trời), `vetTrang` (vệt trăng cong lên trời), `quaDat`, `khe` (đường nứt chạy), `rungDen` (hàng trăm lồng đèn chở bánh), `hoi` (khói, hơi nước), `caMen`, `ongTre`, `banh('xeo'|'u'|'it'|'tet')`, `trungOp`, `moChay`. Soi bằng `scenes/soi-can-trang2.js`.
- Trong `scenes/can-trang.js` có sẵn: `KG` (trời vũ trụ + đèn), `MT`/`dungMT` (đứng trên mặt trăng cong), `XOMCAO` (xóm nhìn từ trên, cửa sổ sáng dần), `TRMUI` (treo người ở đầu mũi trăng), `NS_`/`SUN` (miệng sún khi nói), `CHEO`, `nhuom` (nhuộm cảnh nền sang đêm, gọi TRƯỚC khi thêm nhân vật).
- `nen.json` thêm: `cruop` (cắn giòn RỘP), `ot` (bụng réo), `nut` (nứt gãy), `xeo` (chảo xèo, lửa gặp nước).
- `InstancedMesh`: phần tử chưa đặt ma trận nằm nguyên cỡ ở gốc toạ độ. Luôn đặt tỉ lệ 0 cho tất cả lúc tạo.
- `P()`/`pose()` đặt lại `scale` của thân mỗi khung: muốn phồng bụng thì nhân `scale` SAU khi gọi.
- `rung:[[giây, biên độ, tắt]]` chỉ nhận số; nghiêng khung là `xoay`, không phải `r`, khi gọi `datMay`.
- Người bám tay treo: một tay nắm, một tay vẫy, thân lệch sang bên để cánh tay không khuất sau đầu.
- Người ngồi hàng dọc trên đò cần cách nhau ≥ 0,95, gần hơn là đầu dính vào nhau.

## Trâu, đàn, sương (tập 22)
- `src/con-trau.js` (con trâu diễn được: mắt, mi, tai, đuôi quất, nhai, cười, hát), `src/dan-lon.js` (đàn lon sữa bò, `suong`, `vongSuong`, `bienSuong`, gà, tay ngoắc). Soi bằng `scenes/soi-trau.js`.
- `nen.json` có thêm: `dan` (đàn lon [mốc, nhịp, to, đúng nốt thứ tư?]), `hat` (trâu hát [mốc, nhịp, to, nốt gốc midi, giọng cái?, lệch loa]), `phach` (đuôi quất nhịp).
- Mảng sương quay về máy mà cắt mặt đất thì hiện vệt ngang thẳng băng: cảnh cận trong sương phải ẩn mặt phẳng đất.
- Máy quất nhanh ngang qua nhân vật: `nhoe` cần khoảng 26–30 lát, 7 lát sẽ thấy nhiều bóng người chồng lên nhau.
- Ghế `T5.ghe(.76)` thì ngồi `ngoiGhe(h,x,z,ry,.285)`; cao hơn là chân lơ lửng.

## Cánh cửa về ngày xưa, gian bếp (tập 23)
- `src/cua-xua.js`: `cong(sc,B,{geo})` là cửa sổ nhìn sang một `THREE.Scene` khác bằng cùng máy quay. Trong B chỉ trồng cỏ, lúa phía sau mặt cửa (z<-0,1), nếu không lúa của B hiện ra trước cửa.
- Người bước qua cửa: đặt hai bản nhân vật cùng tư thế, một ở `sc`, một ở B, để cả hai hiện suốt; máy tự che đúng phần. Cửa nhìn ngang (già hoá trẻ): dùng `geo` là một tấm đứng cộng một tấm nằm sát đất, xem cảnh 28 trong `scenes/trung-khon-hon-vit.js`.
- `cua(sc,B).mo(k)`, `canh`, `khung`, `matGo` (mắt sau lỗ gỗ), `bep(sc)` (gian bếp lá, `st(t,{nang,khoi,vat})`), `noiDat`, `caKho`, `hoi`. Vạt nắng `vat` đi ngang mặt người sẽ làm mặt đục: cận mặt trong bếp đặt `vat:0`.
- `src/do-xua.js`: bưởi, mo cau, đèn pin, lu bể, heo cưỡi, ông địa vẽ râu, chó già, cơm cháy bẻ bốn, hai ngón út, phim cũ 2D. Soi bằng `scenes/soi-cua.js`, `scenes/soi-do23.js`.
- Nhân vật: `hair:'dao'` (tóc trái đào), `tai:1` (có tai), `userData.rau.scale` (râu mọc), tuỳ chọn tư thế `vua:1` (tay tự dài vừa tới đích, khuỷu ôm sát; dùng thay `dai` khi ôm, xoa đầu), `quy:1` cùng `userData.ngoi` (quỳ gối thay vì ngồi lơ lửng).
- Ôm nhau: tay đặt lên hông người kia (cách tâm khoảng 0,2), mặt quay về phía máy; người nhỏ thấp hơn để đầu nằm ngang ngực.
- `C.bui` tạo rồi mà có đoạn không gọi thì hiện nguyên cục hồng: gọi `bu(-1,…)` trong đoạn đó.

## Đàn kiến, đồi cây đa, nước lụt (tập 24)
- `src/dan-kien.js`: `bay(sc,n)` (hàng ngàn con kiến thật, mỗi khung đặt `p,d,n,s,di`), `me()` (kiến Mè diễn được), `dayKien` (sợi dây sống toàn kiến, không có lõi), `heoDat`, `manhHeo`, `rangGia`, `giuongMung`, `doi`, `daTo`, `chuKinh` (chữ dán trên kính, kiến khiêng đi được). Soi bằng `scenes/soi-kien.js`.
- Trong `scenes/nuoi-kien.js`: `khieng` (đàn kiến khiêng một vật), `dongK` (dòng kiến theo đường cong), `DOIK` (đồi có đủ đồ của cả xóm), `LUTXOM` (xóm ngập, chỉ còn nóc nhà), `TRONGTHUNG`, `TIEC` (cả xóm quanh nồi cơm), `RANGDI` (hàm răng đi bộ), `GAO`, `DONCO` (nhổ cỏ che ống kính), `NUOCKINH` (nước tạt lên kính).
- `bay`: con đặt `s=0` vẫn có thể hiện ra; muốn giấu thì đẩy xuống `p.y=-9`.
- Khung dọc rất hẹp: vật nằm ngang dài (cây tăm, sợi dây) phải nhìn chéo theo chiều dài, hoặc cho máy bay dọc theo nó.
- Người cầm vật dài: lấy hai điểm bằng `vat.localToWorld(...)` trên cán làm `hands`, tay sẽ luôn dính vào cán.

## Gà, mặt trời, trời đổi giờ (tập 25)
- `src/ga-troi.js`: `ga('dt'|'tp')` (gà trống nhiều lớp lông, diễn được: gáy, phồng ngực, trùm cánh `che`, khàn tiếng, ngủ `nham`), `gaBong` (gà con), `matTo` (con mắt choán màn hình, cho móc câu và vòng lặp), `matTroi` (mặt trời có mặt, `mat`, `tham` quầng thâm, `moHoi`, `tay`), `nui` (núi, `userData.cao(x,z)` để đặt chân), `doiGio` (chỉnh trời, đèn, bóng theo giờ, không chớp). Soi bằng `scenes/soi-ga.js`.
- Trong `scenes/ga-gay.js`: `TG25` (sân có mặt trời chạy theo giờ), `TLUNG` (thung lũng mặt trời ngủ), `MEN` (chăn mây), `LICHBAY` (bão tờ lịch), `KHANCAM` (khăn rằn cầm tay chuyền qua người khác), `RAUDAI`, `TOCPHU`, `HOI25` (hơi thở), `ZZZ25` (chữ ngáy), `GAY25`/`BE` (gáy khớp giọng, bể tiếng).
- Vật khổng lồ tự phát sáng (mặt trời) đứng gần sẽ thành mảng vàng phẳng: giảm `sang` còn .55–.75, cho đáy tối hơn đỉnh, và lùi xa để thấy viền.
- Hai người đối mặt ở khung dọc: xoay mỗi người khoảng 1,0 rad (không phải π/2) thì vẫn thấy mặt cả hai.
- Bịt miệng, nắm râu: kê người bị bịt cao hơn hẳn, người kia lệch sang một bên, tay `dai` 2,2; đầu to nên đứng sát là che mất mặt nhau.
- Hai câu nói cùng lúc: phụ đề chồng lên nhau, cắt khỏi `s.loi` rồi vẽ hai nhãn nổ hai bên.

## Mèo, đuôi lông dài, cục len người (tập 26)
- `src/meo-duoi.js`: mèo diễn được, đuôi lông nhiều lớp đi theo đường cong bất kỳ (`MD.nhipLong(t)` mỗi khung cho lông gợn), chuột. Lông dùng nhiều lớp mỏng nên không lộ lõi; chóp đuôi phải có pháp tuyến riêng, nếu không thấy một cái lỗ ở đỉnh.
- Mặt nước của `J.muong` chỉ soi bóng khi có đủ ba việc: `mg.nuoc.userData.nhuom=1` (không bị `L.nang` nhuộm đè), uniform `C` đặt bán kính lớn hơn bề ngang con mương, và gọi `mg.nuoc.userData.tick(t)`. Thiếu một cái là ra mảng xám phẳng.
- Trong `scenes/meo-dai-duoi.js`: `VAN` (vầng sáng theo gốc di chuyển), `LAMP`, `CAKHO`, `CUCLEN` (cục len người), `CAXOM` (cả xóm trong cục len).
- Tâm đầu người lớn ở y≈1,65, Tèo≈1,38, Bi≈1,15: ngắm máy theo số này, ngắm cao hơn là hụt mặt.
- `cong-cu/tieng-meo.py` tổng hợp tiếng rừ rừ (`RU1`..`RU3`) và tiếng meo nhỏ (`MEO`), thả vào phim bằng `lop` trong `nen.json`.
- `bam` cùng `net` giữ mặt người rõ khi máy lướt theo ngang; máy dừng ở từng điểm xem (cửa, mặt) rồi mới lướt tiếp thì người xem kịp thấy.

## Giọng kể mới (thử từ sau tập 26)
- Nhân bản trên MiniMax từ mẫu 90 giây đã tách nhạc, đọc bằng `minimax:speech-2.6-hd` (2.8 và Cartesia kém giống hơn). Lấy mã giọng bằng `voice_clones_list`.
- Chủ kênh dặn: GIỮ bước nâng cao độ và đổi nhịp cho khớp mẫu: `python3 cong-cu/nang-giong.py vao.wav ra.wav 1.6 1.08 1.10` (PSOLA, đo lại phải ra khoảng 174 Hz, 5,3 tiếng/giây). `cong-cu/khop-tieng.py mau.wav vao.wav ra.wav 5` làm sáng âm sắc theo mẫu.
- Độ giống tối đa thực tế (nửa mẫu so nửa mẫu) là 0,974, nên đừng đuổi theo con số vượt mức đó.

## Giọng kể gốc bản nâng cấp (chủ kênh đặt số, đã đồng ý dùng từ tập 27)
- Giọng gốc đã tạo lại trên tài khoản Speko mới, tên "Giọng kể chuyện" (Cartesia, lấy mã bằng `voice_clones_list`). Thu bằng `cartesia:sonic-3.6`, `excited` hoặc cảm xúc hợp cảnh, `<speed ratio="1.2"/>` và ít quãng nghỉ, để sau đó chỉ phải nói nhanh thêm khoảng 1,1 lần.
- Đích: cao độ 150 Hz (chủ kênh nghe bản 175 Hz rồi dặn hạ xuống 150), độ lên xuống 6 nửa cung, 262–263 tiếng/phút. Chạy `python3 cong-cu/chinh-giong.py vao.wav ra.wav 150 6 262.5 <số tiếng>` rồi kiểm bằng `cong-cu/do-giong.py ra.wav <số tiếng>`. Chỉ áp cho giọng KỂ, không áp cho giọng nhân vật.
- Chỉnh TRƯỚC khi chép lời lấy mốc, vì chỉnh xong mốc thời gian đổi hết.

## Nhấn nhá tinh nghịch (chủ kênh gửi video mẫu, muốn áp dụng; đo ngày 30/12)
- Lời: cụm 2–6 chữ, nói tỉnh bơ; cụm trước bình thường, cụm sau là cú bất ngờ; người kể tự nhại lời thoại ("Bà Tư hỏi: ai biểu khen?"); từ tượng thanh miền Tây ("cái rột", "cái vèo", "mỏng lét"); một câu thoại quay lại cuối phim với nghĩa khác. Học cách làm, không chép lời hay nhân vật của họ.
- Số đo mẫu: 227 tiếng/phút, cao độ giữa các cụm lệch 4,3 nửa cung, bước nhảy giữa hai cụm liền nhau thường 4, lớn nhất 15; nín 0,13–0,35 giây, riêng trước câu cao trào 0,7 giây. Chỗ nhấn chỉ to hơn khoảng 3–5 dB: nghịch là nhờ ĐỔI CAO ĐỘ, không phải la to.
- Làm: đọc liền một lần, mỗi cụm một thẻ cảm xúc và `<break time="400ms"/>` ở giữa, rồi `python3 cong-cu/nhan-nha.py thu.wav ke-hoach.json ra.wav` (kế hoạch: [lời cụm, cao độ, nín trước, dB, nhịp cụm]). Dẫn chuyện 0 hoặc -3, chữ gây cười +5 đến +8, câu chốt tỉnh bơ -5 đến -7. Công cụ tự giữ 150 Hz, độ lên xuống 6, 262–263 tiếng/phút cho cả đoạn. Tham số `-` thay cho tên file ra để xem cụm nào ứng với lời nào.

## Nhạc nền phải vui (chủ kênh chê nhạc tập 26 bản đầu "nghe buồn ngủ")
- Không dùng tiếng nền kéo dài (`pad`) làm chính, không để nhạc đứt đoạn mỗi cảnh một nhịp. Dùng `"vui"` trong `nen.json` (máy ở `nhac_vui.py`): một nhịp 126–130 suốt phim, `"doan":[[từ,đến,kiểu,"C Am F G",giai điệu]]`; kiểu `len` (rón rén), `nhe`, `vui`, `duoi` (rượt đuổi), `am` (ấm nhưng vẫn có nhịp); giai điệu `1 2 3 r d a` hoặc null.
- `lang` chỉ để nín trước cú chốt, mỗi lần dưới 1,3 giây. Khúc cảm động vẫn giữ nhịp nhẹ.
- Mức: `nhac` -17 đến -18, `lui` 4.5–5.5; giọng vẫn phải hơn nền ≥ 10 dB khi nói. Đo bằng `cong-cu/do-nhac.py`: độ rõ nhịp ≥ 0,6 (bản buồn ngủ 0,21), độ sáng ≥ 900 Hz để loa điện thoại nghe được.

## Nhạc chủ đề kênh (điện tử phiêu lưu, bí ẩn, lí lắc)
- `python3 studio/nhac_chu_de.py dai|ngan [khong-giai-dieu] ra.wav`: tự sáng tác, tổng hợp từng nốt; 128 nhịp/phút, La thứ, 75 giây hoặc 30 giây, lặp liền (dùng WAV, vì MP3 chèn khoảng lặng ở đầu cuối). Bản không giai điệu để đặt dưới lời kể.
- Soát bằng `cong-cu/do-nhac.py` và `cong-cu/soat-vong.py` (chỗ nối vòng lặp). Tiếng trầm phải nhỏ: bản đầu trầm lấn hết giai điệu.

## NHẠC THEO CẢNH (luật mới nhất, đè mọi luật nhạc bên dưới và "nhạc nền phải vui")
Chủ kênh chê tập 35 bản đầu: "không thể nhìn cảnh buồn mà nhạc vui mãi được". Từ nay trước khi viết nhạc phải **ghi cảm xúc từng cảnh ra bảng**, rồi mới chia đoạn:
| Cảnh | Nhạc |
|---|---|
| Vui, hài, rượt đuổi | ban guitar bản 3, kiểu `day`, `duoi` |
| Tò mò, rình, bí mật | bản 3, kiểu `ren` |
| Mệt, cô đơn, chờ đợi, tiếc | `canh`: giọng thứ, 65–90 nhịp/phút, guitar dây ni lông rải + hồ cầm, KHÔNG trống, KHÔNG vỗ tay |
| Gấp gáp mà buồn | `canh` lớp `n` (dây nhấn) + vĩ cầm |
| Cú lật cảm động | im hẳn trước, rồi dàn dây dâng lên (`len:[.2,1.15]`), đàn hạc mở vào giọng trưởng |
| Ấm, đoàn tụ | `canh` giọng trưởng, chậm, dương cầm + dàn dây |
| Câu hỏi, câu chốt, khoảnh khắc nín thở | KHÔNG nhạc |
- Máy: `studio/nhac_canh.py` (`"dango":{"v":4,"doan":[…bản 3…],"canh":[…]}`), cách viết ở đầu file, mẫu ở `cong-cu/lam-viec/nen35.py`. Một nét giai điệu (Si Rê Sol La) đi suốt phim, đổi màu theo cảnh.
- Nốt dài rơi vào phách mạnh phải nằm trong hợp âm. Nhạc đổi đúng chỗ cắt cảnh. Cảnh xúc động liền nhau thì viết MỘT bản chạy suốt, đừng bắt đầu lại mỗi cảnh.

## Nhạc guitar thùng (kiểu video mẫu chủ kênh gửi, 30/12)
- Mẫu đo được: MỘT cây guitar gảy ngón, Sol trưởng, ~145 nhịp/phút, không trống; liên tục dưới lời, nhỏ hơn giọng ~10 dB, **ngừng hẳn ở câu chốt**, chỉ búng 1–2 nốt lẻ rồi chơi tiếp.
- `studio/nhac_dan.py` (mô hình dây rung, giai điệu tự viết): `nen.json` → `"dango":{"bpm":145,"doan":[[từ,tới,ô nhịp bắt đầu,"ngat|het|lo"]],"le":[[mốc,"E4 C#4",giây,mức]],"vuot":[[mốc,"G3 … G5",giây/nốt,mức]]}`, `muc.nhac` ≈ -23, `lui` 2. Mẫu dùng: `scenes/khen-nhau.nen.json`. Bản lặp liền: `python3 nhac_dan.py ra.wav 32`.
- **Dùng bản 2** `studio/nhac_dan2.py` (`"dango":{"v":2,…}`): tiếng guitar thu thật từ kho MuseScore_General (MIT), 32 ô nhịp A – A' – B – cao trào, từ ô 8 có đàn thứ hai, trầm và lắc đệm khẽ (`"dem":0` để tắt). Máy mới phải cài: `apt-get install -y fluidsynth musescore-general-soundfont && pip install mido`. `muc.nhac` ≈ -22.6. Màu tiếng khớp video mẫu trong 3 dB ở mọi dải.
- **Chủ kênh chê bản 2 "vẫn còn ru ngủ"**: guitar gảy một mình dù 145 nhịp/phút vẫn hiền. Bản 3 `studio/nhac_dan3.py` (`"dango":{"v":3,"bpm":160,…}`, `muc.nhac` -21.5, `lui` 2.8): guitar chính nảy ngắn + quạt chặt phách yếu + trầm nhún + banjo rải móc kép + giậm chân, vỗ tay, lắc + huýt sáo, vào đủ ban ngay ô đầu. Ngưỡng tự kiểm: ≥ 6 tiếng/giây, độ sáng ≥ 1200 Hz (`do-nhac.py`), sáu nhạc cụ lệch nhau không quá 4 dB.

## Bài học tập 31 (soát lại trước khi giao, 1/1/2027)
- Nhãn nổ `sfx` bị cắt mép: từ tập 31 `ghep31.sh` chèn `kepX31` (ở `hg-0.js`) tự đẩy nhãn vào trong khung 720. Tập mới chép theo. Vẫn phải tự xem nhãn có đè mặt hay đè bảng hiệu không.
- Máy quất nhanh mà cảnh có `bam:1` thì nhân vật hiện 2–3 bóng chồng: thêm `lat:16` (hoặc 20) vào cảnh, `main.js` tự tăng số lát theo độ nhanh của máy, khung đứng yên không tốn thêm.
- Nhún trên nắp, trên ghế: đừng dùng `|sin|` (gần như lúc nào cũng ở trên không). Chia nhịp: 40% chân chạm và khuỵu gối, 60% bay. Gốc chân đặt đúng mặt nắp, không đặt ở đỉnh núm.
- Hạt gạo `ME` cao khoảng .98 x cỡ, gốc ở giữa: đứng trên nắm tay thì đặt `tay.y + .49*cỡ + .04`, cao hơn là lơ lửng.
- Người bước ra khỏi cửa xe: chỉ cho hiện SAU khi cửa mở hết, tay khép trước ngực rồi mới dang, nếu không tay và mặt lòi qua cánh cửa.
- Vòng lặp đầu cuối phải đúng cả VẬT lẫn LỜI: lời nói "trong cái cối" thì hạt phải rớt vô cối. Đáy tối: hình tròn tô chuyển màu, `fog:false`, `colorSpace=SRGBColorSpace`, nếu thiếu sẽ ra màu xanh dương.
- `TM.phoSG` có vỉa hè ở x ≈ `rong`: quán dàn ngang rộng thì tăng `rong` lên 5.4, nếu không lòi mảng xám ở góc đường.
- Trước khi dựng cả phim, soi riêng mép khung: đầu nhân vật CHÍNH không được chạm mép trái, mép phải (tập 31 phải dựng lại 7 cảnh vì sót lỗi này). Lùi máy quay khoảng 10% hoặc dời điểm nhìn. Dời xong xem lại mép bên kia, dễ lòi người đứng ngoài vô khung.

## MÁY DỰNG v5 (1/1/2027): nhân vật đẹp hơn, cử động như người thật, cảnh dày chi tiết. DÙNG TỪ TẬP 32
Chủ kênh yêu cầu "nâng cấp lớn", nhân vật cũ giữ nguyên nét nhận ra. Chỉ bật cho tập mới; tập cũ không gọi `sang5()` nên không đổi (đã so 5 phim cũ trước/sau: lệch 0 điểm ảnh). Sửa `nhan-vat.js`, `ve4.js`, `main.js`, `character.js` thì phải so lại như vậy.
- **Bật:** `import { sang5 } from '../src/ve5.js'; sang5();` thay cho `sang4();`, và `film={v3:1,v4:1,v5:1,…}`. Thiếu `v5:1` thì lò xo đứng im (không có khung mồi). Mẫu: `cong-cu/lam-viec/v5-ghep.sh`, `v5-duoi.js`.
- **File:** `src/ve5.js` (lò xo `loxo`, quán tính `quan`, ánh sáng trời hắt `moiTruong`), `src/nv5.js` (thân, tay chân, bàn tay năm ngón, bàn chân, tóc từng lọn, mặt, `pose5`), `src/kho-nhan-vat.js` (8 nhân vật mới, kính, ria, râu dê, khăn đóng, khăn rằn quấn đầu), `src/canh5.js` (lu, chậu hoa, cây chuối, rào tre, dây phơi, mây, bóng lá, tia nắng).
- **Cử động:** gọi `P(h,t,{…})` như cũ, máy tự lo: lấy đà và dư âm, dồn trọng tâm khi đứng, gót chạm trước rồi lăn bàn chân, hông và vai xoay ngược nhau, áo và tóc trễ theo người, mắt liếc trước đầu quay sau, chớp mắt không đều, tay vung theo lời khi `level`>0. Vận tốc đi phải bằng `walk*cỡ` (hoặc `run*cỡ`), lệch là trượt chân.
- **Nét mặt thêm:** `nghi`, `ranh`, `met`, `me`, `ngu` (cộng calm happy joy worry sad angry squint shock). Nhìn máy khi chạy ngang: `look:[-.9,0]`.
- **Riêng từng nhân vật** (`v5:{…}` trong khai báo): `co` ('so' sơ mi, 'ba' bà ba, 'thun', 'dai' áo dài), `tay`, `quan` (độ dài 0–1), `tui`, `soc`, `yem`, `tapde`, `bung`, `eo`, `bong` (bông tai), `dau` (cỡ đầu), `giay`.
- **Nhân vật mới:** `moi5('coTho'|'chuBa'|'baChin'|'tiMap'|'chiLanh'|'beBong'|'thayDo'|'anhTam')`, cỡ chuẩn `KHO5[ten].s*.84`. Chưa có giọng: chọn giọng và cho chủ kênh nghe trước khi dùng trong tập.
- **Cảnh:** `const k5=C5.canh5(sc,{luc:'ngay'|'chieu'|'dem'})`, mỗi khung gọi `k5(t)`. Khung dọc hẹp: ở độ sâu z chỉ thấy |x| < 0,18 x khoảng cách tới máy.
- **Lỗi đã gặp:** bụi phấn hoa trôi trước áo, trước mặt trông như vết bẩn → `{phan:0}` cho cảnh cận; đi ngang thì sân phải rộng (`{duong:9}`), nếu không chân lẫn trong cỏ; đông người thì hàng sau đứng trên ván, và chỉ cho người ở rìa vẫy tay, nếu không tay che mặt nhau; râu phải mọc từ trong da ra, gốc cắt phẳng trông như dán.
- **Phim thử:** `bash cong-cu/lam-viec/v5-lam.sh` (dựng cảnh bằng máy cũ và máy mới rồi xếp chồng, sau đó giới thiệu nhân vật).

## BÀI HỌC TẬP 32 "Cái bình không cạn" (1/1/2027, tập đầu dựng bằng máy v5)
- **Mẫu làm việc:** cảnh viết rời trong `cong-cu/lam-viec/bk-0…9.js`, `bk-ghep.sh` ghép thành `scenes/binh-khong-can.js` (sửa ở mảnh `bk-*.js`, KHÔNG sửa file ghép). Xem thử: `bk-t.sh <cảnh> <tỉ lệ> ra.jpg <cột> [w h]`. Tiếng: `nen32.py` rồi `nen.py`. Xuất cả phim: `lam32.sh` (khoảng 50 phút). Vá cảnh: `va32.sh 24,25,…`.
- **Người nói mà miệng khép:** phải truyền `level:lv('T',t)` hoặc dùng `N(...)`. Viết `mouth:lv(...)` là sai (ra số, miệng đứng im). Trước khi xuất phim, quét từng lời xem cảnh đó có `N(…,'vai'` hay `level:lv('vai'` chưa, rồi soi 8 khung liền nhau ngay lúc đang nói.
- **Một mắt bạc màu:** đèn điểm đặt gần mặt loá vào tròng mắt phẳng. Gọi `MATKHO(sc)` sau khi đặt đủ nhân vật.
- **Mặt có vệt trắng:** ánh nước, khói, hơi vẽ đè lên mặt thì độ đậm dưới 0,1 và nhoè rộng.
- **Đường đất ban đêm:** màu gốc phải tối (`#6e5846`), màu nhạt sẽ cháy thành sông sữa. Quầng đèn là tấm phẳng, to quá thì cắm xuống đất thành vạch ngang: quầng nhỏ (khoảng 2), phần sáng đất dùng đĩa riêng.
- **Uống nước:** miệng gáo, miệng ly phải che môi; chữ tiếng động không đè mặt; nắp, ấm không che miệng người đang nói.
- **Trộn tiếng:** `lui` 4,2 và đoạn nhạc dưới lời quan trọng để mức 0,65–0,9. Đo bằng `cong-cu/lan.py` (mỗi lời nên hơn nền từ 6 dB).

## BÀI HỌC TẬP 33 "Con chó chôn lời hứa" (1/1/2027, 45 cảnh, máy v5)
- **Mẫu làm việc:** mảnh `cv-0…9.js`, `cv-ga.js` (cảnh 38–45), `cv-duoi.js`, ghép bằng `cv-ghep.sh`. Xem thử `cv-t.sh <cảnh> <tỉ lệ> ra.jpg <cột> [w h]`; đặt `GHEP=0` để khỏi ghép lại. Tiếng `nen33.py`, xuất `lam33.sh`, vá `va33.sh 24,25`, tấm soi `xem33.py 1,2,3 ra.jpg`.
- **Con chó** `src/cho-ven.js`: `ven()` dáng đi, ngồi, nằm, bắt tay, bơi, vẫy đuôi, tai và mắt riêng; `xuong`, `dongXuong` (đống xương), `noHoa` (xương nở bông), `vatHoa` (vạt hoa), `duoiXuong` (đuôi đốt xương). Dùng lại được cho tập khác.
- **Chân trần:** `nguoi(sc,{...TEO,shoe:'#5a2b22',v5:{...TEO.v5,chanTran:1}},…)`. Chỉ đổi màu dép bằng màu da thì quai dép vẫn còn.
- **Bụi, giọt, tia** (`C.bui`, `PHUN`, `vang`): quên gọi cập nhật mỗi khung thì các hạt nằm chồng ở gốc toạ độ thành cục trắng khổng lồ.
- **`tayThan` đè `hands`** cùng bên tay: muốn tay với tới vật thì truyền `tt([..],null)`.
- **Chạy giữa đồng:** nhân vật đứng gần gốc toạ độ, cỏ, dừa, hoa trôi ngược lại theo tấm; nhanh hơn dời máy quay và cỏ gần không bị hụt.
- **Lời thoại đè mặt người đang nằm ngủ:** chỉnh `pd` của cảnh để dòng chữ nằm ở khoảng trống (cửa sổ), đừng để mặc định.
- **Tiếng gõ ngắn** đưa vào `K['lop']` phải đệm im 0,13 giây hai đầu, vì `nen.py` vuốt 0,12 giây mỗi đầu, không đệm thì mất phát gõ. Hàm `ghi`, `lop` trong `nen33.py` lo sẵn (mõ gỗ nhiều cao độ, tiếng nước ụp, chó sủa). File phải ở 44100 Hz.

## CHỐNG DÍNH: máy soát bề mặt thật (từ tập 34, BẮT BUỘC)
Chủ kênh chê tập 33: "lỗi các nhân vật, phụ kiện dính vào nhau lại xuất hiện rồi". Nguyên nhân: `soat-dinh.mjs` chỉ biết NGƯỜI (chó, vịt bị coi là đồ vật), đo bằng hình bầu dục, 8 thời điểm mỗi cảnh; lại còn bỏ qua các chỗ nó đã báo vì cho là "cố ý".
- **Lệnh:** `node soat-xuyen.mjs <phim> [cảnh,cảnh] [--buoc 5] [--px 22]`, khoảng 40 giây cho 45 cảnh. Đo bề mặt thật (`three-mesh-bvh`) giữa người, con vật, đồ vật, 6 lần mỗi giây; báo độ lún theo điểm ảnh, giây và chỗ trên khung hình.
- **Chỗ chạm cố ý** phải ghi vào `scenes/<phim>.cham.json` kèm lý do và mức lún tối đa. Còn chỗ nào không có lý do thì lệnh thoát lỗi. Bộ lệnh dựng (`lam34.sh`, `va34.sh`) phải gọi lệnh này TRƯỚC khi dựng và dừng nếu lỗi.
- **Cấm** ghi lý do cho chỗ chưa phóng to xem bằng mắt. Má kề má, ôm đầu, vật áp tai đều phải dừng ở bề mặt, không được lún.
- Máy này bỏ qua tấm phẳng, đồ trong suốt, đồ nhân bản (cỏ, hạt), vật với vật, và đồ đội, đồ mặc của chính nhân vật. Các chỗ đó vẫn phải soi mắt. Chân với đất thì dùng `soat-chan.mjs`.
- Chạy thử trên tập 33: báo 123 chỗ trong 38 cảnh, máy cũ chỉ báo 43 chỗ trong 17 cảnh. Phóng to 12 chỗ thì phần lớn là lún thật (36 mặt chó vào má, 10 và 33 xương vào đầu, 43 đầu chó sau má, 39 và 41 đuôi vào người); một phần là chạm cố ý (nằm trên chiếu, tay cầm đồ).

## BÀI HỌC TẬP 34 (chung cư, thang máy)
- **Mẫu dựng:** `cong-cu/lam-viec/cx-0.js` + `cx-[a-h].js` + `cx-duoi.js`, ghép bằng `cx-ghep.sh`. Xem nháp: `cx-xem.sh "4,5" "0.1,0.5"`, `cx-t.sh` (phóng to). Dựng: `hinh34.sh` (tự soát dính, còn lỗi là dừng), `nen34.py` + `nen.py`, `lam34.sh` (ghép). Hình với tiếng làm song song được.
- **Quầng sáng dán sát mặt phẳng** (bảng số, đèn) phải là tấm phẳng song song với mặt đó, không dùng `Sprite`: Sprite luôn quay về máy, nhìn xiên thì nửa chìm vô tường, thành vệt đen chéo.
- **Ngồi:** mặt ghế cao hơn .25 thì nhìn như đứng. Dùng ghế thấp .245 và máy chéo 3/4.
- **Chữ tiếng động** đặt ngoài mặt MỌI người trong khung, kể cả lúc chữ đang nảy to nhất. Hay quên ở cảnh cắt giữa chừng.
- **Người thứ ba ló nửa mặt ở mép khung:** hoặc vô hẳn, hoặc ẩn đi.
- **Người chạy vòng** (cảnh 33): soát cả `soat-chan.mjs`, vì chân dẫm lên đá, viền ao mà `soat-xuyen` không báo.
- **Vật rơi** (tờ lịch): cho dạt ra xa mặt người.
- **Cảnh thép lạnh** cần một đèn ấm trước mặt, không thì mặt tái.
- **Dây đèn** gần máy thành vạch đen ngang hình: cảnh cận trời, trăng thì bỏ dây (`bo:['den']`).
- **Tiếng:** gõ vách là tiếng rỗng trầm (`VACH*`), nghe bên kia vách thì lọc trầm (`XA*`); ho dựng bằng hơi; tiếng gõ trùng lời phải hạ còn một phần ba.

## BÀI HỌC TẬP 35 (xe buýt, mưa đêm)
- **Mẫu dựng:** `cong-cu/lam-viec/xb-0.js` + `xb-[a-g].js` + `xb-duoi.js`, ghép bằng `xb-ghep.sh`. Xem nháp nhanh, không đụng file ghép: `xb-nhanh.sh "4,34" "0.1,0.5" ra.jpg cột rộng cao`. Dựng `hinh35.sh`, tiếng `nen35.py` + `nen.py`, ghép `lam35.sh`, soi `xem35.py`.
- **Dán nhân bản (`InstancedMesh`) chưa xếp chỗ thì dồn hết về gốc**, thành quầng chói lạ. `CC.thanhPho` trả về hàm cập nhật: PHẢI gọi trong `up` và gọi một lần lúc dựng.
- **Ngồi ghế xe:** mông cao hơn nệm .022, đùi cách mép trước; người nhỏ (bé chín tuổi) phải ngồi nhích ra trước .27 cho gối gập ngoài mép ghế. Kiểm bằng cả `soat-xuyen` lẫn `soat-chan` (`LUN` là lún thật, `HO` dưới .1 khi chân đung đưa là bình thường).
- **Vật trong xe gần đầu:** quai treo, cột vịn, lưng ghế trước ống kính: cảnh cận thì ẩn bớt cái nằm trên đường đầu đi qua. Nón bảo hiểm đeo sau lưng thì cắm vô lưng ghế, khi ngồi phải cất.
- **Bậc cửa, mặt đường, vỉa hè cao khác nhau:** hằng số `GD` là mặt đường, `HE` là vỉa hè; đứng chờ xe thì dùng `HE`.
- **Gọi `P()` hai lần trong một khung** làm hỏng lò xo cử động: vị trí miệng, tay cần biết trước thì tính một lần lúc dựng.
- **Bảng đèn chạy chữ:** chữ chạy thì khung nào cũng như bị cắt; để đứng yên.
- **Tiếng:** bụng réo dựng có khoang vang 300–1300 Hz (`bung` trong `nen35.py`), chỉ trầm thôi thì loa điện thoại không nghe ra.
- **`soat-xuyen` không thấy mấy thứ này, phải tự soi khung thật phóng to:** đồ mặc trên người (tạp dề lún vô áo khi chạy: dùng `bam:1`), hạt rời lòi qua thành vật đựng (hạt cơm lòi qua chén: thu nhỏ đụn, nhấc lên), và hai mặt phẳng trùng nhau thành sọc đen nhấp nháy (khung cửa, mặt đứng bậc xe: cho lệch ít nhất 1 cm).
- **Tay cầm đồ qua cửa sổ:** tay quá tầm thì `P()` lặng lẽ duỗi hết cỡ rồi dừng, món đồ thành lơ lửng. Phải dời vai lại gần và để bàn tay nằm TRONG khung hình. Đồ chuyền tay: lúc nào cũng có ít nhất một bàn tay chạm.
- **Chữ tiếng động** đặt xong phải xem ở giây chữ to nhất: không được đè mắt người hay mắt con vật.
- **Xem đúng giây cần xem:** `diem35.sh "20:0.1,29:1.5" ra.jpg cột rộng cao`.

## BÀI HỌC TẬP 36 (tiệm đồ chơi, chợ đêm)
- **Mẫu dựng:** `cong-cu/lam-viec/dc-0.js` + `dc-[a-h].js` + `dc-duoi.js`, ghép bằng `dc-ghep.sh`. Nháp `dc-t.sh "3,4" "0.1,0.5" ra.jpg cột rộng cao`; đúng giây: `diem36.sh`. Xuất `hinh36.sh`, vá `va36.sh 2,4`, tiếng `nen36.py` + `nen.py`, ghép `lam36.sh`, soi `xem36.py`.
- **Ba phép soát trước khi xuất, chạy chung được:** `soat-xuyen.mjs` (dính nhau), `soat-chan.mjs` (chân với đất), `soat-can.mjs` (MỚI: vật chắn sát ống kính; tập này bắt được một người khách đi ngang che đen cả hình nửa giây ở cảnh 45 mà ảnh thưa không thấy).
- **Soi khung hình ở ảnh nhỏ 270x480, bảy mốc mỗi cảnh, đủ 45 cảnh TRƯỚC khi xuất.** Xuất bản đầy mất hơn một tiếng; sửa mặt bị cắt mép, chữ che mắt ở bước nháp chỉ mất vài phút. `phong36.py` phóng to mọi chỗ `soat-xuyen` báo.
- **Máy quay đi trên đường cong** (`sin(k*PI)`) hay làm mặt trôi khỏi khung ở giữa cảnh: luôn xem mốc 0.5.
- **Người đi chợ** (`khach:n` trong `TIEM`, `CHO`) đi ngang trước ống kính: cảnh trong tiệm mà máy quay đứng ngoài thì để `khach:0`.
- **Ghế, bàn cho người ngồi** phải theo chân ngắn của nhân vật: bàn ghế quán chè hạ `.20` chân mới chạm đất.
- **Thùng mở nắp** nên xoay cho nắp bật sang bên, nếu không nắp che mặt người mở.
- **Tay với hụt: `soat-tay.mjs` (MỚI).** Tay ngắn hơn đích thì máy lặng lẽ dừng giữa chừng, món đồ thành lơ lửng; tập này cây tuốc nơ vít cảnh 33 treo giữa trời mà ba phép soát kia không báo. Thêm `vua:1` vào `P()` để tay vừa đủ dài. Dòng "đồ cầm rời tay" phải bằng 0; dòng "với hụt đích" thì phóng to bằng `phong-tay.py`, chỉ sửa chỗ nhìn ra được.
- **Người đi nối đuôi, cúi sát nhau:** nhìn chéo thì tóc người trước đè lên mặt người sau dù không dính thật. Giãn cách 1,2 m trở lên và cho tay dài ra (`vua:1`).
- **Vật ngậm ngang mỏ vịt** (búa, tuốc): đầu to phải chìa ra phía không có mặt ai, chúc xuống; để bên này thì che mắt vịt.
- **Đồ trên kệ nằm ngay sau mũi, mắt nhân vật** (con lật đật đỏ thành "mũi hề"): dời máy quay vài phân.
- **Dây đèn chợ** treo cao 2,9–3,35 m: máy quay cất lên quá 2,7 m là dây cắt ngang mặt.

## BÀI HỌC TẬP 37 (nhà ga, quầy thất lạc, biển người)
- **Mẫu dựng:** `cong-cu/lam-viec/qd-0.js` + `qd-[acdefg].js`, ghép `qd-ghep.sh`. Nháp nhiều nhóm một lượt: `qd-g4.sh "0.1,0.5,0.9" 3 38,39 40`; đúng chỗ, ảnh to: `to37.sh 4 a1=29:.2,32:.5 a2=45:.8` (tỉ lệ trong cảnh); dán bảng `dan.py`; phóng to chỗ `soat-xuyen` báo: `phong37.py "4@3.87@.47,.69;…" ra.jpg`. Xuất `hinh37.sh`, vá `va37.sh 2,4`, tiếng `tieng37.sh [ghep]`, ghép `lam37.sh`, soi `xem37.py`.
- **Nhà ga** (`src/nha-ga.js`): `nhaGa`, `quay` (bật tắt `chuong_`, `so`, `bien`, `tru_`), `damDong` (lưới nhân bản, hàng trăm người vẫn nhẹ), `bayBoCau`, `soSach`, `tau`, `phongPhat`, `nhaHem`, `dayCua`. Đám đông là lưới nhân bản nên `soat-xuyen` KHÔNG thấy: khoảng cách phải bảo đảm bằng ô đứng (≥ 1,05 m) và nhìn ảnh.
- **Với tay lên đầu người khác** (chải tóc, lau trán): người nhỏ phải đứng trên ghế hay bục, hai đầu cách nhau từ 1,3 m, người kia cúi xuống. Đừng kéo hai người lại gần cho tay tới, hai cái mặt sẽ chạm nhau.
- **Máy quay qua vai:** người ở phía ống kính phải ẩn (`.visible=false`), không thì cả khung là tóc.
- **Người ngồi quay mặt về −z:** tay và đồ cầm phải đặt ở z NHỎ hơn thân. Lỡ để z lớn hơn thì ly trà nằm sau lưng mà bốn phép soát không báo.
- **Nét phấn khớp người thật:** dò mép bằng tia rồi chiếu lên khung (`VIEN37`, `NETKHOP` trong `qd-f.js`), không vẽ tay.
- **Một nét nhạc cho cả phim:** bảy nốt sol si rê mi rê si la (`NOT` trong `nen37.py`): bà ngân, ông huýt sáo qua loa, rồi dàn dây. Cảnh 21, 34, 36, 40 không có nhạc.
- **`K['nuoc']` để toàn số 0 thì `nen.py` ra NaN,** cả phim im: luôn để một cảnh `.02`.
- **Canh khung sau khi dựng:** `CANH37` trong `qd-0.js` là bảng cảnh → `[dời sang phải, lên, cộng góc nhìn]`, `DM37` thay `datMay`. Mặt bị cắt mép thì sửa một dòng ở bảng, khỏi đụng vào cảnh. Tập mới chép cách này ngay từ đầu (`qd-duoi.js` đặt `CUR37`).
- **Soi từng cảnh 8 hình, hình đầu cảnh cũng phải xem:** cảnh 16 đen bốn khung đầu vì ống kính nằm TRONG cái loa, cảnh 36 trắng bệch vì nằm sau vách. `soat-can` có báo, phải phóng to mà xem, đừng bỏ qua.
- **Hai mặt đất trùng nhau thì nháy** (đường đêm đổi màu từng khung): hạ một mặt xuống 1–2 cm.
- **Nước mắt:** dùng `LE37` (dò tia theo má), bản `LE` cũ nhìn nghiêng thấy giọt lơ lửng.
- **Hai người nhìn nhau qua bàn:** máy đứng ngang hẳn bên hông, mỗi người xoay đầu về phía máy khoảng .4, mới thấy đủ hai khuôn mặt.
- **"Biển người" phải kín khung:** đi dọc nhiều làn, thêm hai làn đi ngang phía sau, chừa lối cho người đang nói.

## BÀI HỌC TẬP 38 (hải đăng, biển đêm, cầu thang xoắn)
- **Kể bằng tín hiệu:** ba nốt lên (mi sol si) là bên này, ba nốt xuống (rê si sol) là bên kia. Mỗi cái nháy đèn là MỘT nốt thuỷ tinh đúng khung hình (`nen38.py`, hàm `nhay`), nhạc cả phim mọc ra từ sáu nốt đó. Nhạc nền kẹp phím lên 2 nên tiếng riêng phải cộng 2 nửa cung mới hoà.
- **Hai đầu to đứng gần nhau là dính:** đầu rộng chừng .66, hai tâm đầu cách dưới .80 là tóc, râu cắm nhau. Xếp người xong mới đặt máy; đông người xếp vòng thì nới bán kính, đừng ép góc. Máy soát giờ in luôn hai khối nào chạm và chạm ở đâu (`↔ … tại x,y,z`).
- **Khung hình:** chạy tấm soi 7 khung mỗi cảnh ngay sau khi tách người, vì tách ra thì mặt hay bị mép khung cắt đôi. Cách chữa theo thứ tự: nới góc, dời máy, ẩn người ngoài ống kính ở lớp cắt đó.
- **Quầng sáng (quang, loeK) là tấm phẳng trong suốt:** người ngồi trước đèn sẽ bị tấm đó chém ngang mặt thành mảng màu lạ. Cận mặt gần đèn thì tắt quầng.
- **Ghế:** ghế băng cao .29 thì chân người lớn vừa chạm sàn; .37 là hở cả tấc.
- **Chạm tay cận cảnh:** ngón "chi" là một mẩu ngắn, `CHAM` phải để khoảng âm (-.012) ngón mới chạm thật; luôn phóng to đúng giây gõ.
- **Máy bám theo nhân vật** làm nhoè mặt: dùng `koLia:t=>6` ở cảnh đó.
- **Đầu hở khỏi cổ:** `DUNGTOC` (tóc dựng) từng co giãn luôn cả sọ vì viền đen của sọ bị nhận nhầm là tóc. Nay bỏ qua khối có da. Sau mỗi lần co giãn hay đặt đầu bằng tay (`GUC`), phóng to khúc cổ mà xem; bốn phép soát không báo lỗi này.
- **Đèn nháy trả lời phải thấy trọn:** chỗ có hai người đứng xem, tính góc hở giữa hai cái đầu rồi mới đặt ngọn đèn vào đó (cảnh 45).
- **Nước mắt người có râu:** `LE38(sc,h,-.195)` cho giọt dừng trên má, mặc định -.30 chảy đè lên râu.
- **Phụ đề đè chữ trên đạo cụ** (sổ, bảng): mở góc nhìn bằng `CANH38` cho dòng chữ cuối nằm trên phụ đề, rồi soát dính lại vì khung rộng lộ thêm tay.

