# -*- coding: utf-8 -*-
"""『あめふり郵便局』特別編「はじめての、こんにちは」(建国記念の日). Same format as ../story.py"""
SHOTS = [
 ("village", 2.8, .6, [
  ("N", "二月十一日。建国記念の日。国の、はじまりを、思う日です。", "Ngày 11 tháng 2, ngày Kỷ niệm Dựng nước. Ngày nghĩ về buổi khởi đầu của đất nước.", {"say": "にがつ、じゅういちにち。けんこくきねんの日。国の、はじまりを、思う日です。", "gap": .8}),
  ("N", "なにかの、はじまりの日には。たいてい、小さな雨が、ふっているものなのです。", "Ngày bắt đầu của một điều gì đó, thường có một cơn mưa nhỏ.", {"fe": "chime"}),
 ]),
 ("title", 6.5, 0, []),
 ("office", 1.6, .6, [
  ("PO", "局長！ 建国って、なんですか？", "Trưởng bưu cục! Dựng nước là gì ạ?", {"gap": .5}),
  ("KY", "国を、つくること、だな。……うむ。むずかしい。ケロ。", "Là tạo ra một đất nước. ...Ừm. Khó nhỉ. Ộp.", {"say": "国を、つくること、だな。うむ。むずかしい。ケロ。", "gap": .5}),
  ("HA", "おおむかしの人が、国をはじめたことを、思う日だって。学校で、ならったよ。", "Là ngày nhớ về những người xưa đã lập nên đất nước. Ở trường em học rồi.", {"gap": .6}),
  ("PO", "じゃあ、この郵便局にも、はじまりの日が、あるんですか？", "Vậy bưu điện này cũng có ngày bắt đầu ạ?", {"fe": "ping"}),
 ]),
 ("silence", .8, .6, [
  ("KY", "……あるとも。", "...Có chứ.", {"say": "あるとも。", "gap": 1.0}),
  ("N", "そのとき。雨つぶがひとつ、窓をたたいて、手紙に変わりました。", "Đúng lúc ấy, một giọt mưa gõ cửa sổ rồi hóa thành lá thư.", {"fx": "drop", "fe": "spark"}),
 ]),
 ("tiny", .6, .7, [
  ("PO", "わあ、ちっちゃい手紙！ 豆つぶみたいだ！", "Oa, lá thư bé xíu! Như hạt đậu!", {"fx": "pop"}),
  ("HA", "ええと……。こんにちは。……それだけ。", "Ừm... Xin chào. ...Chỉ có thế.", {"say": "ええと。こんにちは。それだけ。", "gap": .7}),
  ("KY", "ほう。こんにちは、か。", "Ồ. Xin chào à.", {}),
 ]),
 ("sender", .6, .8, [
  ("KY", "差出人は、先週、引っこしてきた子だな。宛先は、まだ、名前を知らんらしい。", "Người gửi là đứa trẻ mới chuyển đến tuần trước. Người nhận thì hình như nó còn chưa biết tên.", {"say": "差出人は、先週、ひっこしてきた子だな。あてさきは、まだ、名前を知らんらしい。"}),
  ("PO", "名前も知らない子に、こんにちは？", "Chào một bạn còn chưa biết tên ạ?", {}),
  ("KY", "いちばん短くて、いちばん、勇気のいる手紙だ。", "Lá thư ngắn nhất, mà cũng cần can đảm nhất.", {"sp": .95, "fe": "up"}),
 ]),
 ("kei", 1.6, .8, [
  ("N", "そのころ。公園の、すみっこに。女の子がひとり、かさをさして、立っていました。", "Lúc ấy, ở góc công viên, một cô bé đứng một mình che ô.", {"gap": .6}),
  ("N", "名前は、ケイ。この町に、来たばかり。", "Tên bé là Kei. Bé vừa mới đến thị trấn này.", {"gap": .6}),
  ("N", "屋根の下から、楽しそうな笑い声が、きこえます。", "Từ dưới mái che vọng ra tiếng cười vui vẻ.", {}),
 ]),
 ("kei_try", .8, 1.0, [
  ("KE", "……こ。……こんに。", "...X. ...Xin ch.", {"say": "こ、こんに。", "sp": .85, "gap": .9}),
  ("N", "小さな声は、かさの中で、雨の音に、まぎれてしまいました。", "Giọng nói nhỏ lẫn vào tiếng mưa trong tán ô.", {"gap": .7}),
  ("KE", "……やっぱり、いいや。", "...Thôi vậy.", {"say": "やっぱり、いいや。", "st": "Sad", "sw": .5, "sp": .92, "fe": "down"}),
 ]),
 ("wait_poko", .8, .9, [
  ("PO", "ぼく、すぐに届けてきます！", "Cháu đi giao ngay đây ạ!", {"gap": .4}),
  ("KY", "まて、ポコ。その前に、ひとつ、話をきいていけ。", "Khoan đã Poko. Trước khi đi, nghe ta kể chuyện này đã.", {"gap": .7}),
  ("KY", "わしが、生まれてはじめて、はこんだ手紙もな。その、こんにちは、だったのだ。", "Lá thư đầu tiên trong đời ta giao, cũng chính là chữ xin chào ấy.", {"fe": "heart"}),
 ]),
 # ---------------------------------------------------------- long ago
 ("fb_valley", 2.0, .8, [
  ("KY", "まだ、この町が、なかったころ。川の、こっちと、むこうに、ふたつの村が、あった。", "Hồi thị trấn này còn chưa có, hai bên bờ sông có hai ngôi làng.", {"gap": .7}),
  ("KY", "ふたつの村は、仲がわるかった。どうしてなのか、もう、だれも、おぼえておらんのにな。", "Hai làng ghét nhau. Dù chẳng còn ai nhớ vì sao.", {}),
 ]),
 ("fb_shout", .6, .7, [
  ("SO", "おい！ こっちを、見るな！", "Này! Đừng có nhìn sang đây!", {"gap": .4}),
  ("SB", "そっちこそ、見るな！", "Bên đó mới đừng nhìn!", {"gap": .6}),
  ("KY", "これが、まいあさの、あいさつだった。", "Đó là câu chào mỗi sáng.", {"fe": "pluck"}),
 ]),
 ("fb_hollow", 1.2, 1.0, [
  ("KY", "わしは、木のほらあなで、ぼうしをかぶって、待っておった。郵便局、と、看板を出してな。", "Ta đội mũ ngồi đợi trong hốc cây, treo tấm biển đề Bưu điện.", {"gap": .7}),
  ("KY", "だが、手紙は、いちども、来なかった。", "Nhưng chẳng có lá thư nào đến cả.", {"gap": .8}),
  ("KF", "……今日も、だれも、こない。", "...Hôm nay cũng không có ai đến.", {"say": "今日も、だれも、こない。", "st": "Sad", "sw": .4}),
 ]),
 ("fb_rain", .8, .8, [
  ("KY", "そんな、ある雨の日。ひとつの雨つぶが、わしの手の上で、手紙に、なったのだ。", "Rồi một ngày mưa, một giọt nước rơi xuống tay ta và hóa thành lá thư.", {"fe": "spark", "gap": 1.0}),
  ("KF", "わあ……！ 手紙だ。ほんものの、手紙だ！", "Oa...! Thư. Một lá thư thật!", {"say": "わあ！ 手紙だ。ほんものの、手紙だ！", "st": "Happy", "sw": .6}),
 ]),
 ("fb_first", .5, .7, [
  ("KF", "こんにちは。……川のむこうの、赤い、はんてんの子へ。", "Xin chào. ...Gửi bạn áo hanten đỏ bên kia sông.", {"say": "こんにちは。川のむこうの、赤い、はんてんの子へ。"}),
 ]),
 ("fb_stones", 1.2, .8, [
  ("KY", "書いたのは、タスケという子だ。毎日、川のほとりで、ひとり、石をなげておった。", "Người viết là cậu bé tên Tasuke. Ngày nào cậu cũng ném đá một mình bên sông.", {"fe": "splash", "gap": .9}),
  ("KY", "むこう岸にも、おなじように、石をなげる子が、いた。", "Bờ bên kia cũng có một đứa trẻ ném đá y như vậy.", {"fe": "splash", "gap": .9}),
  ("KY", "ぽちゃん、となげれば。ぽちゃん、と、かえってくる。ふたりだけの、ひみつの、あそびだった。", "Tõm một cái, bên kia lại tõm một cái đáp lời. Trò chơi bí mật của riêng hai đứa.", {}),
 ]),
 ("fb_rule", .6, .9, [
  ("KY", "でも、声をかけることは、村の決まりで、ゆるされなかった。", "Nhưng luật làng không cho phép lên tiếng gọi nhau.", {"gap": .7}),
  ("KF", "……届けなきゃ。でも、橋が、ない。", "...Phải giao thôi. Nhưng không có cầu.", {"say": "届けなきゃ。でも、橋が、ない。"}),
 ]),
 ("fb_swim", .6, .6, [
  ("KY", "冬の川は、つめたくて、はやい。小さなカエルには、海みたいなものだ。", "Sông mùa đông lạnh và xiết. Với chú ếch nhỏ, nó như biển cả.", {"gap": .6}),
  ("KF", "……でも、待ってる人が、いるんだ。えいっ！", "...Nhưng có người đang đợi. Hây!", {"say": "でも、待ってる人が、いるんだ。えいっ！", "fe": "splash", "gap": .9}),
  ("KF", "つ、つめたいー！", "L-lạnh quááá!", {"st": "Surprise", "fx": "splash"}),
 ]),
 ("fb_arrive", .8, .7, [
  ("CH", "……カエルさん？", "...Bác ếch?", {"say": "カエルさん？", "gap": .7}),
  ("KF", "あ、あめふり郵便局、です。お手紙を、お届けに、きました。……くしゅん！", "B-Bưu điện Ngày Mưa đây ạ. Cháu mang thư đến. ...Hắt xì!", {"say": "あ、あめふり郵便局、です。お手紙を、お届けに、きました。くしゅん！", "fe": "pop"}),
 ]),
 ("fb_read", .8, .9, [
  ("CH", "こんにちは。……わあ。", "Xin chào. ...Oa.", {"say": "こんにちは。わあ。", "gap": .8, "fe": "up"}),
  ("CH", "わたしも。わたしも、ずっと、言いたかったの！", "Mình cũng vậy. Mình cũng muốn nói từ lâu lắm rồi!", {"st": "Happy", "sw": .7, "gap": .6}),
  ("CH", "ねえ、カエルさん。おへんじも、はこんでくれる？", "Này bác ếch. Bác chuyển thư trả lời giúp cháu nhé?", {"gap": .8}),
  ("KF", "……はい！ よろこんで！", "...Vâng! Rất sẵn lòng!", {"say": "はい！ よろこんで！", "st": "Happy", "sw": .6}),
 ]),
 ("fb_many", .8, .7, [
  ("KY", "それから、まいにち、まいにち、わしは、泳いだ。", "Từ đó, ngày nào ta cũng bơi qua sông.", {"gap": .5}),
  ("TA", "今日は、なにをたべた？", "Hôm nay bạn ăn gì?", {"fx": "splash", "gap": .4}),
  ("CH", "おいもだよ。タスケは？", "Khoai. Còn Tasuke?", {"fx": "splash", "gap": .4}),
  ("TA", "おれも、いも！", "Tớ cũng khoai!", {"fx": "splash", "gap": .5}),
  ("KF", "……くしゅん！ ……くしゅん！", "...Hắt xì! ...Hắt xì!", {"say": "くしゅん！ くしゅん！", "fx": "pop"}),
 ]),
 ("fb_fever", .8, .7, [
  ("KY", "そして、とうとう。熱を出して、岸で、たおれてしまったのだ。", "Rồi cuối cùng ta lên cơn sốt, ngã gục trên bờ.", {"fe": "down", "gap": .8}),
  ("TA", "カエルさん！ ……おーい！ カエルさんが、たいへんなんだ！", "Bác ếch! ...Này! Bác ếch nguy rồi!", {"say": "カエルさん！ おーい！ カエルさんが、たいへんなんだ！", "gap": .5}),
  ("CH", "お薬なら、うちにあるよ！ いま行く！ ……ああ、橋が、ない！", "Nhà mình có thuốc! Mình sang ngay! ...Ôi, không có cầu!", {"say": "お薬なら、うちにあるよ！ いま行く！ ああ、橋が、ない！", "st": "Sad", "sw": .4}),
 ]),
 ("fb_adults", .6, .8, [
  ("SO", "だれだ！ むこうの村と、口をきいておるのは！", "Đứa nào! Đứa nào nói chuyện với làng bên kia!", {"fx": "taiko", "gap": .5}),
  ("TA", "おこられても、いい！ カエルさんが、しんじゃうよ！", "Bị mắng cũng được! Bác ếch chết mất!", {"gap": .5}),
  ("TA", "このカエルさんは、おれたちの、こんにちはを、はこんでくれたんだ！", "Chính bác ếch này đã mang lời chào của tụi cháu đi!", {"st": "Sad", "sw": .3}),
 ]),
 ("fb_quiet", 1.0, 1.0, [
  ("KY", "大人たちは、だまった。雨の音だけが、しておった。", "Người lớn im lặng. Chỉ còn tiếng mưa.", {"sp": .94, "gap": 1.4}),
  ("SB", "……丸太なら、うちの村に、ある。", "...Gỗ tròn thì làng tôi có.", {"say": "まるたなら、うちの村に、ある。", "gap": 1.0}),
  ("SO", "……なわなら、うちの村に、ある。", "...Dây thừng thì làng tôi có.", {"say": "なわなら、うちの村に、ある。", "fe": "heart"}),
 ]),
 ("fb_build", .8, .7, [
  ("KY", "それは、ひと晩の、できごとだった。", "Chuyện diễn ra chỉ trong một đêm.", {"fx": "clack*3", "fe": "clack*4", "gap": 1.2}),
  ("KY", "朝。川の上に、はじめての、橋が、かかっておった。", "Buổi sáng, trên dòng sông đã có cây cầu đầu tiên.", {"fe": "big"}),
 ]),
 ("fb_meet", 1.8, 1.6, [
  ("TA", "……こんにちは。", "...Xin chào.", {"say": "こんにちは。", "sp": .92, "gap": .9}),
  ("CH", "……こんにちは！", "...Xin chào!", {"say": "こんにちは！", "st": "Happy", "sw": .8, "gap": 1.0}),
  ("KY", "手紙より、ずっと、いい声だった。", "Hay hơn trong thư nhiều.", {"sp": .94}),
 ]),
 ("fb_wake", .8, 1.0, [
  ("KF", "……あれ。みんな、いる。", "...Ơ. Mọi người đều ở đây.", {"say": "あれ。みんな、いる。", "gap": .7}),
  ("SO", "カエルの、局長さん。これからも、たのみますぞ。", "Bác trưởng bưu cục ếch. Từ nay cũng nhờ bác nhé.", {"gap": .6}),
  ("KF", "きょ、局長？ ……ぼ、ぼくが？", "T-trưởng bưu cục? ...C-cháu á?", {"say": "きょ、局長？ ぼ、ぼくが？", "st": "Surprise", "fe": "ping"}),
 ]),
 ("fb_town", 1.0, 1.4, [
  ("KY", "ふたつの村は、ひとつの町になった。それが、この町の、はじまりの日だ。", "Hai ngôi làng trở thành một thị trấn. Đó là ngày khởi đầu của thị trấn này.", {"sp": .95, "fe": "chime"}),
 ]),
 # ---------------------------------------------------------- now
 ("office2", 1.2, .8, [
  ("HA", "だから、局長さん、なんだね。", "Thì ra vì thế mà gọi là trưởng bưu cục.", {"gap": .5}),
  ("PO", "局長……。かっこいいです！", "Trưởng bưu cục... Ngầu quá ạ!", {"say": "局長。かっこいいです！", "gap": .5}),
  ("KY", "ケロッ。ま、まあな。", "Ộp. Ừ, ừ thì.", {"gap": .8, "fe": "croak"}),
  ("KY", "国も、町も、郵便局も。はじまりは、いつも、だれかの、こんにちは、だ。", "Đất nước, thị trấn hay bưu điện cũng vậy. Khởi đầu luôn là lời xin chào của ai đó.", {"sp": .95}),
 ]),
 ("go", .5, .4, [
  ("PO", "いってきます！", "Cháu đi đây ạ!", {"fe": "whoosh"}),
 ]),
 ("park", 1.4, .7, [
  ("PO", "ケイちゃん！ あめふり郵便局です！", "Kei ơi! Bưu điện Ngày Mưa đây!", {"gap": .5}),
  ("KE", "えっ。……たぬき？", "Hả. ...Lửng?", {"say": "えっ。たぬき？", "fx": "pop", "gap": .6}),
  ("HA", "このお手紙、だれに届けたい？", "Bạn muốn gửi lá thư này cho ai?", {}),
 ]),
 ("kei_tell", .6, .9, [
  ("KE", "……あの、みどりの服の子。でも、いいの。名前も、しらないし。", "...Bạn áo xanh kia. Nhưng thôi. Mình còn không biết tên bạn ấy.", {"say": "あの、みどりの服の子。でも、いいの。名前も、しらないし。", "gap": .9}),
  ("KE", "前の町でもね。さいごまで、言えなかったの。こんにちは、って。", "Ở thị trấn cũ cũng vậy. Đến cuối cùng mình vẫn không nói được câu xin chào.", {"st": "Sad", "sw": .4, "sp": .94}),
 ]),
 ("haru_tell", .5, .8, [
  ("HA", "わたしもね、最初は、こわかったよ。ポコに、声をかけるの。", "Mình lúc đầu cũng sợ lắm. Sợ bắt chuyện với Poko ấy.", {"gap": .4}),
  ("PO", "えっ、そうなの？", "Ơ, thế á?", {"gap": .4}),
  ("HA", "だって、しゃべる、たぬきだもん。", "Vì đó là con lửng biết nói mà.", {"st": "Happy", "sw": .6, "gap": .6}),
  ("KE", "……ふふっ。", "...Hì hì.", {"say": "うふふっ。", "st": "Happy", "sw": .8, "fe": "up"}),
 ]),
 ("fade", .8, .8, [
  ("PO", "たいへん！ 雨が、やんじゃう！ 手紙が、きえちゃう！", "Nguy rồi! Mưa sắp tạnh! Lá thư biến mất mất!", {"gap": .8}),
  ("KE", "……わたし。", "...Mình.", {"say": "わたし。", "gap": .9, "fe": "heart"}),
  ("KE", "わたし、じぶんで、行く。", "Mình sẽ tự đi.", {"sp": .95}),
 ]),
 ("ten_steps", 1.0, 1.2, [
  ("N", "十歩。九歩。八歩。ほんのすこしの道が、川みたいに、ひろく見えます。", "Mười bước. Chín bước. Tám bước. Đoạn đường ngắn mà trông rộng như con sông.", {"say": "じゅっぽ。きゅうほ。はっぽ。ほんのすこしの道が、川みたいに、ひろく見えます。", "fx": "step*8", "sp": .95}),
 ]),
 ("hello", 1.0, 1.6, [
  ("KE", "……こ、こんにちは！", "...X-xin chào!", {"say": "こ、こんにちは！", "gap": 1.2}),
  ("N", "雨の音が、すっと、やみました。", "Tiếng mưa bỗng ngừng hẳn.", {"fe": "spark"}),
 ]),
 ("yuta", .8, .8, [
  ("YU", "……こんにちは！", "...Xin chào!", {"say": "こんにちは！", "st": "Happy", "sw": .8, "gap": .6, "fe": "chime"}),
  ("YU", "なあんだ！ ぼくもずっと、声をかけようと、思ってたんだ！", "Trời ạ! Mình cũng định bắt chuyện từ lâu rồi!", {"gap": .5}),
  ("YU", "でも、なんて言えばいいか、わからなくてさ。", "Nhưng mình không biết phải nói gì.", {}),
 ]),
 ("two", .8, .9, [
  ("HA", "あれ？ ポコ、もう一通、あるよ。", "Ơ? Poko, còn một lá nữa này.", {"say": "あれ？ ポコ、もういっつう、あるよ。", "gap": .5}),
  ("PO", "ユウタくんから、ケイちゃんへ。……こんにちは、だって！", "Từ Yuta gửi Kei. ...Xin chào, cậu ấy viết thế!", {"say": "ユウタくんから、ケイちゃんへ。こんにちは、だって！", "gap": .7}),
  ("N", "おなじ日に。おなじ手紙が、ふたつ。", "Cùng một ngày, hai lá thư giống hệt nhau.", {"fe": "heart"}),
 ]),
 ("play", 1.0, 1.0, [
  ("YU", "ぼく、ユウタ！ いっしょに、あそぼう！", "Mình là Yuta! Chơi cùng nhau đi!", {"st": "Happy", "sw": .6, "gap": .4}),
  ("KE", "うん！ わたし、ケイ！", "Ừ! Mình là Kei!", {"st": "Happy", "sw": .8, "gap": .9}),
  ("N", "町のまんなかの、古い橋には。いまも、小さな文字が、のこっています。", "Trên cây cầu cũ giữa thị trấn, đến giờ vẫn còn dòng chữ nhỏ.", {}),
 ]),
 ("plaque", .8, 1.4, [
  ("N", "こんにちは橋。", "Cầu Xin Chào.", {"say": "こんにちは、ばし。", "sp": .92, "fe": "big"}),
 ]),
 ("epi_office", 1.4, .9, [
  ("PO", "局長！ はじまりの日、おめでとうございます！", "Trưởng bưu cục! Chúc mừng ngày khởi đầu ạ!", {"gap": .4}),
  ("KY", "む。なんだ、これは。……新しい、看板？", "Hử. Cái gì đây. ...Biển hiệu mới?", {"say": "む。なんだ、これは。新しい、看板？", "gap": .5}),
  ("HA", "みんなで、つくったの！", "Tụi cháu cùng làm đấy!", {"st": "Happy", "sw": .6, "gap": .7}),
  ("KY", "……ケ、ケロ。……雨もりだな。目の上に、雨もりが、しておる。", "...Ộ, ộp. ...Dột rồi. Dột ngay trên mắt ta.", {"say": "ケ、ケロ。雨もりだな。目の上に、雨もりが、しておる。", "sp": .95, "fe": "drop"}),
 ]),
 ("epi_window", 1.4, 1.2, [
  ("N", "あたらしい町。あたらしい学校。あたらしい、しごと。", "Thị trấn mới. Trường mới. Công việc mới.", {"gap": .7}),
  ("N", "はじまりの日は、だれでも、ひとりぼっちです。", "Ngày đầu tiên, ai cũng một mình.", {"gap": .9}),
  ("N", "でも、たった五文字で、橋は、かかります。", "Nhưng chỉ cần một câu chào là đủ bắc một cây cầu.", {"say": "でも、たった、ごもじで、橋は、かかります。", "gap": .9}),
  ("N", "あした、だれかに、言ってみませんか。……こんにちは、と。", "Ngày mai bạn thử nói với ai đó nhé. ...Xin chào.", {"say": "あした、だれかに、言ってみませんか。こんにちは、と。"}),
 ]),
 ("closing", 1.2, 2.2, [
  ("N", "あめふり郵便局。今日の配達は、これで、おしまいです。", "Bưu điện Ngày Mưa. Việc giao thư hôm nay đến đây là hết.", {"gap": .8}),
  ("PO", "すてきな、はじまりを！", "Chúc bạn một khởi đầu thật đẹp!", {}),
 ]),
 ("credits", 20.0, 0, []),
]
CAST = {
 "N":  ("ナレーター", "ami", "よふかし", 1.0, 1.10, 0),
 "PO": ("ポコ", "amitaro", "Neutral", 1.0, 1.00, 2.5),
 "KY": ("局長", "M2", "Neutral", 1.0, 1.08, -1.5),
 "HA": ("ハル", "F2", "Neutral", 1.0, 1.04, 2.5),
 "KE": ("ケイ", "F1", "Neutral", 1.0, 1.06, 3.5),
 "YU": ("ユウタ", "M1", "Neutral", 1.0, 1.00, 5.0),
 "KF": ("子ガエル", "M2", "Neutral", 1.0, 1.00, 5.0),
 "TA": ("タスケ", "M1", "Neutral", 1.0, 1.02, 4.0),
 "CH": ("チヨ", "F2", "Neutral", 1.0, 1.02, 3.5),
 "SO": ("村おさ", "M2", "Neutral", 1.0, 1.06, -.5),
 "SB": ("むこうの村おさ", "M1", "Neutral", 1.0, 1.10, -2.0),
}
CHAPTERS = [("village", "はじまりの日"), ("tiny", "五文字の手紙"), ("kei", "かさの中の声"), ("fb_valley", "ふたつの村"), ("fb_swim", "はじめての配達"), ("fb_fever", "橋のない川"), ("fb_meet", "こんにちは"), ("park", "ケイの手紙"), ("ten_steps", "十歩の川"), ("epi_office", "新しい看板")]
