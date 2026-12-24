# -*- coding: utf-8 -*-
"""『あめふり郵便局』第十五話「千回めの、はじめまして」(七夕). Same format as ../story.py"""
SHOTS = [
 ("village", 2.6, .7, [
  ("N", "七月七日。七夕。……空は、朝から、雨でした。", "Ngày 7 tháng 7, Thất Tịch. ...Trời mưa từ sáng.", {"say": "しちがつ、なのか。たなばた。空は、朝から、雨でした。", "gap": .7}),
  ("N", "広場の、大きな笹に。みんなの、ねがいごとが、ぬれて、ゆれています。", "Trên cây tre lớn ở quảng trường, điều ước của mọi người ướt mưa đung đưa.", {"say": "ひろばの、大きなササに。みんなの、ねがいごとが、ぬれて、ゆれています。", "fe": "chime"}),
 ]),
 ("title", 6.5, 0, []),
 ("sasa", 1.4, .8, [
  ("PO", "できた！ 『プリンが、空から、ふってきますように』！", "Xong! 'Mong pudding từ trên trời rơi xuống'!", {"say": "できた！ プリンが、空から、ふってきますように！", "st": "Happy", "sw": .5, "fx": "paper", "gap": .5}),
  ("HA", "ポコ……。それ、いたいと思う。", "Poko à... Thế thì đau lắm đấy.", {"fe": "pluck", "gap": .4}),
  ("KY", "皿も、いっしょに、ねがっておけ。", "Nhớ ước luôn cả cái đĩa.", {"say": "おさらも、いっしょに、ねがっておけ。", "fe": "croak"}),
 ]),
 ("aoi", 1.0, .9, [
  ("AO", "……雨が、やみますように。雨が、やみますように。", "...Mong mưa tạnh. Mong mưa tạnh.", {"gap": .6}),
  ("HA", "アオイちゃん。それ、ぜんぶ、おなじ、おねがい？", "Aoi ơi. Tất cả đều cùng một điều ước à?", {"gap": .5}),
  ("AO", "だって、雨だと。織姫さまと、彦星さま、会えないんでしょ？", "Thì nếu mưa, Chức Nữ và Ngưu Lang không gặp được nhau mà?", {"say": "だって、雨だと。おりひめさまと、ひこぼしさま、会えないんでしょ？", "st": "Sad", "sw": .3}),
 ]),
 ("ky_river", .8, .8, [
  ("KY", "うむ。雨がふると、天の川の水が、ふえる。橋が、かけられんのだ。", "Ừm. Mưa thì nước sông Ngân dâng lên, không bắc được cầu.", {"say": "うむ。雨がふると、あまのがわの水が、ふえる。橋が、かけられんのだ。", "gap": .5}),
  ("PO", "一年に、一回なのに！？", "Một năm chỉ có một lần mà!?", {"st": "Surprise", "sw": .5, "fe": "down"}),
 ]),
 ("aoi_tell", .8, .9, [
  ("AO", "わたしもね。今日、一年ぶりに、友だちに会うの。", "Em cũng thế. Hôm nay em gặp lại bạn sau một năm.", {"say": "わたしもね。きょう、一年ぶりに、友だちに会うの。", "gap": .5}),
  ("AO", "ナツちゃん。とおくの町に、ひっこしちゃったの。夕方の電車で、来るんだ。", "Bạn Natsu. Bạn ấy chuyển đến thị trấn xa. Chuyến tàu chiều nay bạn ấy đến.", {"gap": .5}),
  ("HA", "わあ！ 楽しみだね！", "Oa! Háo hức nhỉ!", {"st": "Happy", "sw": .4, "fe": "up"}),
 ]),
 ("aoi_scared", .8, 1.0, [
  ("AO", "……うん。でも、ちょっと、こわい。", "...Vâng. Nhưng em hơi sợ.", {"st": "Sad", "sw": .4, "gap": .6}),
  ("AO", "一年だよ。もし、かわってたら。もし、わたしのこと。……もう、好きじゃなかったら。", "Một năm rồi. Nhỡ bạn ấy thay đổi. Nhỡ bạn ấy... không còn quý em nữa.", {"st": "Sad", "sw": .5, "sp": .95, "fe": "drop"}),
 ]),
 ("letters", .8, .8, [
  ("PO", "わっ！ 手紙が、ふたつ！", "Oa! Hai lá thư!", {"st": "Surprise", "sw": .4, "fx": "drop*2", "gap": .4}),
  ("HA", "きらきら、してる。……星のかけらが、ついてる。", "Lấp lánh quá. ...Có dính mảnh sao này.", {"fe": "spark"}),
 ]),
 ("letter_h", .6, .9, [
  ("HK", "織姫へ。一年ぶりです。ぼくの顔を、おぼえていますか。……会うのが、すこし、こわいです。彦星。", "Gửi Chức Nữ. Đã một năm rồi. Nàng còn nhớ mặt ta không? ...Ta hơi sợ khi gặp lại. Ngưu Lang.", {"say": "おりひめへ。一年ぶりです。ぼくの顔を、おぼえていますか。会うのが、すこし、こわいです。ひこぼし。", "sp": .97}),
 ]),
 ("letter_o", .5, 1.0, [
  ("OR", "彦星さまへ。一年ぶりです。わたし、すこし、かわったかもしれません。……会うのが、すこし、こわいです。織姫。", "Gửi Ngưu Lang. Đã một năm rồi. Có lẽ thiếp đã thay đổi đôi chút. ...Thiếp hơi sợ khi gặp lại. Chức Nữ.", {"say": "ひこぼしさまへ。一年ぶりです。わたし、すこし、かわったかもしれません。会うのが、すこし、こわいです。おりひめ。", "sp": .97, "fe": "heart"}),
 ]),
 ("same", .8, .9, [
  ("AO", "……おなじだ。織姫さまたちも、こわいんだ。", "...Giống em. Chức Nữ và Ngưu Lang cũng sợ.", {"say": "おなじだ。おりひめさまたちも、こわいんだ。", "st": "Surprise", "sw": .3, "gap": .7}),
  ("KY", "雨の七夕はな。あめふり郵便局の、いちばん高い、配達の日だ。", "Thất Tịch ngày mưa là ngày giao thư cao nhất của Bưu điện Ngày Mưa.", {"say": "雨のたなばたはな。あめふり郵便局の、いちばん高い、はいたつの日だ。", "gap": .5}),
  ("PO", "高い……？ って、もしかして。", "Cao...? Chẳng lẽ là.", {"fe": "ping"}),
 ]),
 ("grow", .8, .8, [
  ("KY", "空の上だ！ しっかり、つかまれ！", "Trên trời! Bám cho chắc!", {"st": "Happy", "sw": .4, "fx": "bell", "gap": .5}),
  ("N", "りん、とベルがなると。笹は、ぐんぐん、ぐんぐん、のびて。", "Chuông vừa reo 'keng', cây tre cứ thế vươn lên, vươn lên mãi.", {"say": "りん、とベルがなると。ササは、ぐんぐん、ぐんぐん、のびて。", "fe": "whoosh"}),
 ]),
 ("climb", .4, .8, [
  ("PO", "た、たかい、たかい、たかーい！", "C-cao, cao, cao quá!", {"st": "Fear", "sw": .5, "fx": "wind", "gap": .4}),
  ("AO", "雲の中に、はいるよ！", "Vào trong mây rồi!", {"st": "Surprise", "sw": .4, "fe": "whoosh"}),
 ]),
 # ---------------------------------------------------------- above the clouds
 ("above", 1.6, 1.4, [
  ("AO", "……わあ。", "...Oa.", {"st": "Surprise", "sw": .3, "sp": .9, "fx": "chime", "gap": .9}),
  ("HA", "雲の上は、はれてる。……雨の日も、空の上は、いつも、星空なんだ。", "Trên mây trời quang. ...Thì ra ngày mưa, phía trên bầu trời vẫn luôn đầy sao.", {"sp": .95, "fe": "spark*2"}),
 ]),
 ("roar", .8, .8, [
  ("N", "けれど、天の川は。ごうごうと、うずをまいて。いまにも、あふれそうでした。", "Nhưng sông Ngân cuộn xoáy ầm ầm, chực tràn bờ.", {"say": "けれど、あまのがわは。ごうごうと、うずをまいて。いまにも、あふれそうでした。", "fe": "splash"}),
 ]),
 ("practice", 1.0, .8, [
  ("HK", "や、やあ！ ひさしぶり！ ……ちがうな。", "C-chào! Lâu rồi nhỉ! ...Không phải.", {"gap": .5}),
  ("HK", "元気だった？ ……ふつうすぎる。", "Nàng khỏe chứ? ...Bình thường quá.", {"gap": .5}),
  ("US", "モウ。いいかげんに、してください。百回めですよ。", "Bò~ thôi đủ rồi ạ. Lần thứ một trăm rồi đấy.", {"say": "もう。いいかげんに、してください。ひゃっかいめですよ。", "fe": "pluck"}),
 ]),
 ("ushi", .6, .8, [
  ("PO", "牛さんが、しゃべった！", "Bò biết nói kìa!", {"say": "うしさんが、しゃべった！", "st": "Surprise", "sw": .5, "gap": .4}),
  ("US", "タヌキさんも、しゃべってますよ。", "Cậu lửng chó cũng nói đấy thôi.", {"gap": .5}),
  ("PO", "……ほんとだ！", "...Ừ nhỉ!", {"fe": "ping"}),
 ]),
 ("hk_tell", .8, 1.0, [
  ("HK", "三百六十四日。話したいことを、いっぱい、ためてきたんだ。", "Ba trăm sáu mươi tư ngày, ta đã dành dụm biết bao điều muốn kể.", {"say": "さんびゃくろくじゅうよっか。話したいことを、いっぱい、ためてきたんだ。", "gap": .6}),
  ("HK", "なのに、会うまえになると。……頭のなかが、まっ白になる。", "Vậy mà sắp gặp thì... đầu óc lại trống rỗng.", {"sp": .96, "gap": .6}),
  ("AO", "……わたしも、です。", "...Em cũng thế ạ.", {"fe": "heart"}),
 ]),
 ("kasa_come", .6, .9, [
  ("KS", "たいへんです、たいへんです！", "Nguy rồi, nguy rồi!", {"st": "Fear", "sw": .4, "fx": "bird", "gap": .4}),
  ("KS", "川の水が、ふえすぎて。わたしたちカササギだけでは、橋が、かけられません！", "Nước sông dâng quá cao. Chỉ có loài chim khách chúng tôi thì không bắc nổi cầu!", {"st": "Sad", "sw": .3, "fe": "down"}),
 ]),
 ("relief", 1.0, 1.1, [
  ("HK", "そうか。……今年は、だめか。", "Vậy à. ...Năm nay không được rồi.", {"sp": .95, "gap": .8}),
  ("HK", "いやだな。……いま、すこし、ほっとした自分が、いる。", "Thật đáng ghét. ...Vừa rồi trong lòng ta có chút nhẹ nhõm.", {"st": "Sad", "sw": .4, "sp": .93, "fe": "drop"}),
 ]),
 ("relief2", .8, 1.0, [
  ("AO", "わたしも。……電車、とまればいいのにって、ちょっとだけ、思った。", "Em cũng vậy. ...Em đã thoáng ước giá mà tàu dừng chạy.", {"st": "Sad", "sw": .4, "sp": .95, "gap": .7}),
  ("HA", "でも。……会いたいんでしょう？", "Nhưng... hai người muốn gặp mà, đúng không?", {"gap": .9}),
  ("HK", "……会いたい。", "...Muốn gặp.", {"gap": .4}),
  ("AO", "……会いたい。", "...Muốn gặp.", {"fe": "chime"}),
 ]),
 ("boat", .8, .9, [
  ("PO", "ぼくが、とどけてくる！ ……かさは、ひっくりかえすと、ふねになるんだ！", "Để cháu đi giao! ...Ô mà lật ngược lại là thành thuyền đấy!", {"st": "Happy", "sw": .4, "fx": "pop", "gap": .5}),
  ("HA", "ポコ、気をつけて！", "Poko, cẩn thận nhé!", {"st": "Fear", "sw": .3, "fe": "splash"}),
 ]),
 ("cross", .6, .9, [
  ("PO", "わ、わ、わーっ！ ……お、おちない。ぜったい、おちない！", "Oa, oa, oaaa! ...K-không rơi. Nhất định không rơi!", {"st": "Fear", "sw": .4, "fx": "splash", "gap": .5}),
  ("N", "ちいさな、かさの舟は。くるくる、まわりながら。むこう岸へ。", "Con thuyền ô nhỏ cứ xoay tròn, xoay tròn, sang tới bờ bên kia.", {"say": "ちいさな、かさのふねは。くるくる、まわりながら。むこうぎしへ。", "fe": "splash:.5"}),
 ]),
 ("ori_meet", 1.0, .9, [
  ("PO", "ゆ、郵便です……。彦星さまから……。", "T-thư đây ạ... Của Ngưu Lang...", {"say": "ゆ、ゆうびんです。ひこぼしさまから。", "gap": .5}),
  ("OR", "まあ！ びしょぬれで。……ありがとう、ちいさな郵便屋さん。", "Ôi! Ướt hết cả rồi. ...Cảm ơn cháu, người đưa thư bé nhỏ.", {"say": "まあ！ びしょぬれで。ありがとう、ちいさなゆうびんやさん。", "fe": "heart"}),
 ]),
 ("ori_read", 1.0, 1.0, [
  ("OR", "……ふふ。あの人も、こわいのね。", "...Hì. Chàng cũng sợ à.", {"sp": .95, "gap": .7}),
  ("PO", "織姫さまも、こわいの？ 何回も、会ってるのに？", "Chức Nữ cũng sợ ạ? Dù đã gặp bao nhiêu lần rồi?", {"say": "おりひめさまも、こわいの？ なんかいも、会ってるのに？", "gap": .6}),
  ("OR", "毎年よ。毎年、前の日は、ねむれないの。", "Năm nào cũng thế. Năm nào đêm trước ta cũng không ngủ được.", {"say": "毎年よ。毎年、まえの日は、ねむれないの。", "sp": .95, "fe": "chime"}),
 ]),
 ("ori_ask", .8, 1.0, [
  ("OR", "ポコさん。あの人に、つたえて。『今年も、あれで、いきましょう』って。", "Poko này, nhắn chàng giúp ta: 'Năm nay cũng làm như mọi khi nhé'.", {"say": "ポコさん。あの人に、つたえて。ことしも、あれで、いきましょう、って。", "gap": .5}),
  ("PO", "あれ……？ あれって、なに？", "Như mọi khi...? Là thế nào ạ?", {"fe": "ping"}),
 ]),
 # ---------------------------------------------------------- the umbrella bridge
 ("idea", 1.0, .9, [
  ("AO", "ポコが、かえってきた！ ……ねえ、かさ。しずまなかったね。", "Poko về rồi! ...Này, cái ô không chìm nhỉ.", {"st": "Happy", "sw": .3, "gap": .6}),
  ("AO", "かさだ！ かさを、いっぱい、ならべたら。橋に、なるよ！", "Ô! Nếu xếp thật nhiều ô thì sẽ thành cầu!", {"st": "Happy", "sw": .5, "fe": "big"}),
 ]),
 ("ky_call", .8, .8, [
  ("KY", "よし。……町のみんなに、かりるとしよう。", "Được. ...Ta sẽ mượn của mọi người trong thị trấn.", {"fx": "bell*3", "gap": .5}),
  ("N", "りん、りん、りーん。ベルの音が、雨といっしょに、町へ、おりていきます。", "Keng, keng, keeng. Tiếng chuông theo mưa xuống thị trấn.", {"fe": "bell"}),
 ]),
 ("town_up", 1.0, 1.0, [
  ("YI", "あれ？ わたしの、かさが！", "Ơ? Cái ô của em!", {"st": "Surprise", "sw": .4, "fx": "whoosh", "gap": .4}),
  ("SO", "とんでく！ ……空に、のぼってくよ！", "Bay đi rồi! ...Bay lên trời kìa!", {"st": "Happy", "sw": .4, "gap": .5}),
  ("N", "赤いかさ。青いかさ。きいろいかさ。町じゅうのかさが、空へ、空へ。", "Ô đỏ, ô xanh, ô vàng. Ô của cả thị trấn bay lên trời.", {"fe": "up*2"}),
 ]),
 ("wet", .6, 1.0, [
  ("N", "みんな、びしょぬれになって。それでも、空を見て、わらっていました。", "Ai cũng ướt sũng, vậy mà vẫn nhìn trời mỉm cười.", {"sp": .97, "fe": "heart"}),
 ]),
 ("bridge", .8, 1.2, [
  ("KS", "みんな、もちばに、ついて！ いっせいの、せ！", "Mọi người vào vị trí! Một, hai, ba!", {"st": "Happy", "sw": .4, "fx": "bird*2", "gap": .5}),
  ("N", "ぽん。ぽん。ぽん、ぽん、ぽん。……天の川に、かさの橋が、かかりました。", "Bụp. Bụp. Bụp, bụp, bụp. ...Cầu ô đã bắc qua sông Ngân.", {"say": "ぽん。ぽん。ぽん、ぽん、ぽん。あまのがわに、かさの橋が、かかりました。", "fx": "pop*5", "fe": "big"}),
 ]),
 ("push", .8, .9, [
  ("HK", "あ、足が。……うごかない。", "C-chân ta... không nhúc nhích.", {"gap": .5}),
  ("US", "モウ！ 行きなさい！", "Bòo! Đi đi!", {"say": "もう！ いきなさい！", "st": "Angry", "sw": .3, "fx": "clack", "fe": "whoosh"}),
 ]),
 ("face", 1.4, 1.6, [
  ("N", "橋の、まんなか。……ふたりは、だまって。むかいあいました。", "Giữa cầu. ...Hai người lặng lẽ đứng đối diện nhau.", {"sp": .94, "fe": "heart*2"}),
 ]),
 ("hajime", .8, 1.4, [
  ("HK", "……はじめまして。", "...Rất vui được làm quen.", {"sp": .92, "gap": .9}),
  ("OR", "……はじめまして。", "...Rất vui được làm quen.", {"sp": .92, "fe": "chime", "gap": .8}),
  ("PO", "えっ。……えええっ！？", "Hả. ...Hảaa!?", {"say": "えっ。えええっ！？", "st": "Surprise", "sw": .5, "fe": "pluck"}),
 ]),
 ("secret", .8, 1.0, [
  ("OR", "一年たったら。あなたも、わたしも、すこし、あたらしい人でしょう？", "Sau một năm, chàng và thiếp đều đã là người mới một chút, phải không?", {"sp": .95, "gap": .7}),
  ("OR", "だから、毎年。はじめまして、から、はじめるの。", "Thế nên năm nào chúng ta cũng bắt đầu từ 'rất vui được làm quen'.", {"sp": .95, "fe": "heart"}),
 ]),
 ("secret2", .8, 1.4, [
  ("HK", "そうしたら。毎年、もう一回。……好きに、なれるだろう？", "Như thế thì năm nào cũng được thêm một lần... phải lòng nhau, đúng không?", {"say": "そうしたら。毎年、もういっかい。好きに、なれるだろう？", "sp": .93, "gap": .8}),
  ("OR", "これで、千回め。……千回めの、はじめまして。", "Lần này là lần thứ một nghìn. ...Lời chào làm quen thứ một nghìn.", {"say": "これで、せんかいめ。せんかいめの、はじめまして。", "sp": .93, "fe": "big"}),
 ]),
 ("aoi_get", 1.0, 1.0, [
  ("AO", "……はじめまして、から。", "...Bắt đầu từ lời chào làm quen.", {"gap": .7}),
  ("HK", "こわいのはね。それだけ、大切だからさ。……行っておいで。", "Ta sợ là vì điều đó quý giá đến thế. ...Đi đi cháu.", {"say": "こわいのはね。それだけ、大切だからさ。いっておいで。", "sp": .96, "fe": "whistle"}),
 ]),
 ("slide", .6, .8, [
  ("HA", "たいへん！ 夕方の電車だ！", "Chết rồi! Chuyến tàu chiều!", {"st": "Surprise", "sw": .4, "gap": .3}),
  ("PO", "すべりおりるよーっ！", "Trượt xuống nàooo!", {"st": "Happy", "sw": .5, "fx": "whoosh", "fe": "whoosh"}),
 ]),
 # ---------------------------------------------------------- the station
 ("station", 1.2, 1.0, [
  ("N", "雨の駅。……電車の、ドアが、ひらきます。", "Nhà ga trong mưa. ...Cửa tàu mở ra.", {"fx": "train", "fe": "bell", "gap": .6}),
  ("AO", "……ナツ、ちゃん？", "...Natsu?", {"say": "ナツ、ちゃん？", "sp": .93}),
 ]),
 ("natsu", 1.0, 1.6, [
  ("N", "髪が、みじかくなって。背が、のびて。……知らない子みたいな、ナツちゃんが、いました。", "Tóc ngắn đi, người cao lên. ...Natsu đứng đó như một cô bé xa lạ.", {"say": "かみが、みじかくなって。せが、のびて。知らない子みたいな、ナツちゃんが、いました。", "sp": .96, "fe": "heart"}),
 ]),
 ("silence", 1.6, 1.2, [
  ("PO", "……ふたりとも、なんにも、いわないね。", "...Cả hai chẳng nói gì nhỉ.", {"gap": .4}),
  ("HA", "……しいっ。", "...Suỵt.", {"say": "しいっ。"}),
 ]),
 ("aoi_say", 1.2, 1.2, [
  ("AO", "……は、はじめまして！", "...R-rất vui được làm quen!", {"say": "は、はじめまして！", "gap": .5}),
  ("NA", "えっ？", "Hả?", {"st": "Surprise", "sw": .3, "gap": .5}),
  ("AO", "アオイです。八さいです。この一年で、二重とびが、できるように、なりました！", "Mình là Aoi, tám tuổi. Năm qua mình đã nhảy dây kép được rồi!", {"say": "アオイです。はっさいです。この一年で、にじゅうとびが、できるように、なりました！", "gap": .4}),
  ("AO", "トマトも、たべられます。……背は、二センチしか、のびませんでした！", "Mình ăn được cả cà chua. ...Chiều cao thì chỉ thêm được hai xăng-ti!", {"say": "トマトも、たべられます。せは、にセンチしか、のびませんでした！", "fe": "heart"}),
 ]),
 ("natsu_say", 1.0, 1.4, [
  ("NA", "……はじめまして。ナツです。", "...Rất vui được làm quen. Mình là Natsu.", {"gap": .5}),
  ("NA", "この一年で、髪を、きりました。友だちが、三人、できました。", "Năm qua mình đã cắt tóc. Đã có thêm ba người bạn.", {"say": "この一年で、かみを、きりました。友だちが、さんにん、できました。", "gap": .5}),
  ("NA", "……でも。アオイちゃんは、ひとりも、いませんでした。", "...Nhưng chẳng ai trong số đó là Aoi cả.", {"st": "Sad", "sw": .4, "sp": .92, "fe": "chime"}),
 ]),
 ("hug", .6, 1.6, [
  ("AO", "ナツちゃん……！", "Natsu...!", {"st": "Sad", "sw": .4, "fe": "big", "gap": .8}),
  ("NA", "わすれられてたら、どうしようって。……電車のなか、ずっと、こわかった。", "Mình cứ lo nhỡ cậu quên mình. ...Suốt trên tàu mình đã sợ lắm.", {"st": "Sad", "sw": .5, "sp": .95, "gap": .5}),
  ("AO", "わたしも！ わたしも、だよ……！", "Mình cũng thế! Mình cũng vậy...!", {"st": "Sad", "sw": .4, "fe": "heart"}),
 ]),
 # ---------------------------------------------------------- the evening
 ("fall", 1.4, 1.2, [
  ("N", "その夜。……空から、かさが、ふってきました。", "Tối hôm ấy. ...Những chiếc ô từ trên trời rơi xuống.", {"fx": "chime", "gap": .6}),
  ("PO", "見て！ かさのなかに、星が、いっこずつ、はいってる！", "Nhìn này! Trong mỗi chiếc ô có một ngôi sao!", {"st": "Happy", "sw": .5, "fe": "spark*3"}),
 ]),
 ("curtain", 1.0, 1.2, [
  ("HA", "わたし、わかった。七夕の雨は、涙じゃなくて。……カーテンなんだね。", "Em hiểu rồi. Mưa Thất Tịch không phải nước mắt, mà là... tấm rèm.", {"say": "わたし、わかった。たなばたの雨は、なみだじゃなくて。カーテンなんだね。", "sp": .96, "gap": .5}),
  ("KY", "うむ。ふたりきりに、してやろう、というわけだ。", "Ừm. Để hai người được riêng tư đấy.", {"fe": "heart"}),
 ]),
 ("tanzaku", 1.0, 1.4, [
  ("N", "アオイちゃんは。たんざくを、一まいだけ、かきなおしました。", "Aoi viết lại chỉ một tấm giấy điều ước.", {"say": "アオイちゃんは。たんざくを、いちまいだけ、かきなおしました。", "gap": .5}),
  ("AO", "来年も。はじめまして、が、できますように。", "Mong sang năm lại được nói 'rất vui được làm quen'.", {"sp": .95, "fe": "chime"}),
 ]),
 ("epi_office", 1.4, .8, [
  ("PO", "プリン、ふってこなかったなあ……。", "Pudding chẳng rơi xuống gì cả...", {"st": "Sad", "sw": .3, "gap": .5}),
  ("HA", "あれ？ 空から、小包だよ。……牛乳？", "Ơ? Có bưu kiện từ trên trời. ...Sữa à?", {"say": "あれ？ 空から、こづつみだよ。ぎゅうにゅう？", "fx": "drop", "gap": .5}),
  ("US", "モウ、お礼です。……プリンの、ざいりょうに、どうぞ。", "Bò~ quà cảm ơn đây. ...Làm nguyên liệu pudding nhé.", {"say": "もう、おれいです。プリンの、ざいりょうに、どうぞ。", "gap": .4}),
  ("PO", "ふってきたー！", "Rơi xuống rồi!", {"st": "Happy", "sw": .6, "fe": "up"}),
 ]),
 ("epi_window", 1.4, 1.2, [
  ("N", "ひさしぶりに会う、だれかに。なんて言えばいいか、わからないときは。", "Khi gặp lại ai đó sau thời gian dài mà không biết nói gì.", {"gap": .8}),
  ("N", "はじめまして、から。……もう一回、はじめて、みませんか。", "Bạn thử bắt đầu lại một lần nữa... từ câu 'rất vui được làm quen' nhé?", {"say": "はじめまして、から。もういっかい、はじめて、みませんか。", "sp": .95, "fe": "chime"}),
 ]),
 ("closing", 1.2, 2.2, [
  ("N", "あめふり郵便局。今日の配達は、これで、おしまいです。", "Bưu điện Ngày Mưa. Việc giao thư hôm nay đến đây là hết.", {"gap": .8}),
  ("PO", "はじめまして、ポコです！ ……また、きてね！", "Rất vui được làm quen, mình là Poko! ...Lại ghé nhé!", {"st": "Happy", "sw": .3}),
 ]),
 ("credits", 20.0, 0, []),
]
CAST = {
 "N":  ("ナレーター", "ami", "よふかし", 1.0, 1.10, 0),
 "PO": ("ポコ", "amitaro", "Neutral", 1.0, 1.00, 2.5),
 "KY": ("局長", "M2", "Neutral", 1.0, 1.08, -1.5),
 "HA": ("ハル", "F2", "Neutral", 1.0, 1.04, 2.5),
 "AO": ("アオイ", "F1", "Neutral", 1.0, 1.02, 3.2),
 "NA": ("ナツ", "F2", "Neutral", 1.0, 1.04, 3.8),
 "HK": ("彦星", "M1", "Neutral", 1.0, 1.06, .8),
 "OR": ("織姫", "F2", "Neutral", 1.0, 1.10, 0),
 "US": ("牛", "M2", "Neutral", 1.0, 1.08, -2.5),
 "KS": ("カササギ", "F1", "Neutral", 1.0, .98, 4.5),
 "YI": ("ユイ", "F1", "Neutral", 1.0, 1.02, 4.0),
 "SO": ("ソウタ", "M2", "Neutral", 1.0, 1.02, 5.0),
}
CHAPTERS = [("village", "雨の七夕"), ("letters", "星のかけらの、ふたつの手紙"), ("above", "雲の上の天の川"), ("practice", "彦星と、しゃべる牛"), ("cross", "かさの舟"), ("bridge", "かさの橋"), ("hajime", "はじめまして"), ("station", "一年ぶりの、ナツちゃん"), ("fall", "かさが、ふってきた"), ("epi_office", "空からの小包")]
for _s in SHOTS:  # the voice reads the line without the pause dots
    for _l in _s[3]:
        if "……" in _l[1] or "『" in _l[1]: _l[3].setdefault("say", _l[1].replace("……", "").replace("『", "").replace("』", ""))
