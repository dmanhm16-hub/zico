# -*- coding: utf-8 -*-
"""『あめふり郵便局』 script. Single source of truth for voice, subtitles and timing.

SHOTS: list of (shot_id, lead_in_sec, tail_sec, lines)
line:  (who, ja, vi, opts)
  opts: say   = text actually fed to the TTS when it differs from the subtitle
        gap   = silence after the line (sec, default .45)
        st    = TTS style, sp = speed multiplier
"""

SHOTS = [
 # ------------------------------------------------------------ opening
 ("village", 3.0, .6, [
  ("N", "雨の日にだけ、ひらく郵便局があります。", "Có một bưu điện chỉ mở cửa vào những ngày mưa.", {"gap": 1.0}),
  ("N", "山のふもとの、大きなクスノキの、根っこの中。", "Nằm dưới chân núi, bên trong gốc rễ của một cây long não khổng lồ.", {"gap": .3}),
 ]),
 ("tree", 1.0, .5, [
  ("N", "雨つぶがひとつ、屋根をたたくと、窓に、あかりがともります。", "Khi hạt mưa đầu tiên gõ lên mái, ánh đèn lại sáng lên trong ô cửa sổ.", {"gap": .8}),
  ("N", "そこに届くのは、だれかが心にしまったまま、言えなかった言葉たち。", "Gửi đến nơi ấy là những lời ai đó đã cất trong tim mà chưa thể nói ra.", {}),
 ]),
 ("title", 6.5, 0, []),
 # ------------------------------------------------------------ office
 ("office_wide", 1.4, .4, [
  ("N", "今日は、新入りのポコの、はじめての配達の日です。", "Hôm nay là ngày đi giao thư đầu tiên của Poko, nhân viên mới.", {"gap": .5}),
  ("KY", "ポコ！ ポコや！ 準備はできたか？", "Poko! Poko ơi! Chuẩn bị xong chưa?", {}),
  ("PO", "はいっ、局長！ 帽子、よし！ かばん、よし！ かさ、よし！", "Dạ, thưa trưởng bưu cục! Mũ, xong! Túi, xong! Ô, xong!", {"gap": 1.0}),
  ("KY", "……ポコ。それは、葉っぱだ。", "…Poko. Đó là cái lá.", {"say": "ポコ。それは、葉っぱだ。"}),
 ]),
 ("leaf_gag", .4, .4, [
  ("PO", "えへへ。なんだか、これがいちばん落ち着くんです。", "Hì hì. Không hiểu sao cầm cái này cháu thấy yên tâm nhất.", {}),
  ("KY", "だめだめ。配達員は、局のかさを使うこと。ほれ。", "Không được đâu. Người đưa thư phải dùng ô của bưu cục. Này.", {"gap": 1.0}),
 ]),
 ("past_door", 1.0, .8, [
  ("N", "ポコは、ちょうど一年前の、ひどい嵐の夜。郵便局の前に、たおれていた子だぬきでした。", "Đúng một năm trước, trong một đêm bão lớn, Poko là chú lửng con nằm gục trước cửa bưu điện.", {"gap": .7}),
  ("N", "どこから来たのか。その前に、何をしていたのか。なにひとつ、おぼえていないのです。", "Từ đâu đến, trước đó đã làm gì... chú chẳng nhớ một điều gì.", {}),
 ]),
 ("drop_letter", 1.2, .8, [
  ("KY", "いいか、ポコ。人はな、言えなかった言葉を、心の中にためている。", "Nghe này Poko. Con người ta cứ giữ những lời chưa nói ở trong lòng.", {"gap": .5}),
  ("KY", "ごめんね。ありがとう。ほんとうは、大好き。", "Xin lỗi. Cảm ơn. Thật ra, tớ quý cậu lắm.", {"gap": .7, "sp": .92}),
  ("KY", "それが空にのぼって、雲になり、雨になる。その雨つぶを、手紙に変えるのが、わしらの仕事だ。", "Những lời ấy bay lên trời, thành mây rồi thành mưa. Việc của chúng ta là biến hạt mưa thành thư.", {"gap": .7}),
  ("PO", "雨つぶが、手紙に……。", "Hạt mưa... thành thư...", {"say": "雨つぶが、手紙に。"}),
 ]),
 ("office_rule", .6, 1.0, [
  ("KY", "ただし、約束がひとつ。雨がやむまでに、届けること。", "Nhưng có một điều phải nhớ. Phải giao xong trước khi mưa tạnh.", {"gap": .5}),
  ("KY", "雨がやめば、手紙は、ただの水に、もどってしまう。", "Mưa tạnh thì thư sẽ trở lại thành nước.", {"gap": .8}),
  ("PO", "雨がやむまで……。わかりました！ いってきます！", "Trước khi mưa tạnh... Cháu hiểu rồi! Cháu đi đây!", {}),
 ]),
 # ------------------------------------------------------------ deliveries
 ("town_walk", 3.0, .4, [
  ("N", "一通目は、港のゲンさんから、奥さんの、トメさんへ。", "Lá thư đầu tiên: từ ông Gen ở bến cảng gửi vợ là bà Tome.", {"say": "いっつうめは、港のゲンさんから、奥さんの、トメさんへ。"}),
 ]),
 ("tome", 1.6, 1.2, [
  ("GE", "毎朝の味噌汁、うまい。……四十年、言えんかった。", "Canh miso mỗi sáng ngon lắm. ...Bốn mươi năm rồi tôi chưa nói được.", {"gap": 1.0, "say": "毎朝の味噌汁、うまい。よんじゅうねん、いえんかった。"}),
  ("TO", "あらまあ。……今日は、お豆腐、おまけしちゃおうかしらね。", "Ôi chao. ...Hôm nay chắc phải cho thêm đậu phụ mới được.", {"say": "あらまあ。今日は、お豆腐、おまけしちゃおうかしらね。"}),
 ]),
 ("mike", 1.0, 1.4, [
  ("N", "二通目は、三毛猫のミケから、飼い主のユウタくんへ。", "Lá thứ hai: từ mèo tam thể Mike gửi cậu chủ Yuta.", {"say": "につうめは、三毛猫のミケから、飼い主のユウタくんへ。", "gap": .8}),
  ("MI", "花瓶を割ったのは、わたしです。おこらないでほしいニャ。", "Người làm vỡ lọ hoa là em. Đừng giận em nha, meo.", {"gap": 1.1}),
  ("YU", "ミケ！ おまえかあ！", "Mike! Hóa ra là mày!", {}),
 ]),
 ("windows", 1.2, 1.6, [
  ("N", "三通目、四通目。手紙が届くたびに、町の窓に、ぽっ、ぽっと、あたたかいあかりがともります。", "Lá thứ ba, lá thứ tư... Mỗi khi thư đến, những ô cửa trong thị trấn lại lần lượt sáng lên ấm áp.", {"say": "さんつうめ、よんつうめ。手紙が届くたびに、町の窓に、ぽっ、ぽっと、あたたかいあかりがともります。", "gap": 1.6}),
  ("PO", "えへへ。言葉って、あかりみたいだ。", "Hì hì. Lời nói giống như ánh đèn vậy.", {}),
 ]),
 # ------------------------------------------------------------ last letter
 ("last_letter", 1.4, .8, [
  ("N", "かばんの底に、さいごの一通が、残りました。", "Dưới đáy túi còn lại lá thư cuối cùng.", {"say": "かばんの底に、さいごのいっつうが、残りました。"}),
  ("PO", "あれ？ この手紙、宛名が、書いてない。", "Ơ? Lá thư này không ghi tên người nhận.", {"gap": .6}),
  ("N", "水色の、小さな封筒。手にのせると、ふしぎと、ほんのり、あたたかいのです。", "Một phong bì nhỏ màu xanh nước. Đặt lên tay, lạ thay, thấy hơi ấm.", {}),
 ]),
 ("office_back", 1.2, .6, [
  ("KY", "ふむ。宛先のない手紙か。残念だが、これは届けられん。雨がやんだら、水にかえる。", "Hừm. Thư không có địa chỉ. Tiếc là không giao được. Mưa tạnh, nó sẽ về lại thành nước.", {}),
  ("PO", "でも……この手紙、あったかいんです。", "Nhưng mà... lá thư này ấm lắm ạ.", {"gap": 1.3}),
  ("KY", "……あったかい？", "...Ấm ư?", {"say": "あったかい？", "gap": 1.0}),
  ("KY", "そうか。おまえには、あったかいのか。", "Vậy à. Với cháu thì nó ấm à.", {"gap": .9}),
 ]),
 ("office_go", .3, .5, [
  ("KY", "差出人なら、わかる。丘の上の家の、ハルという子だ。", "Người gửi thì ta biết. Là cô bé tên Haru ở ngôi nhà trên đồi.", {"gap": .5}),
  ("KY", "雨雲は、もう、うすくなっておる。いそげよ、ポコ。", "Mây mưa đã mỏng dần rồi. Nhanh lên nhé, Poko.", {}),
  ("PO", "はいっ！", "Vâng!", {}),
 ]),
 # ------------------------------------------------------------ Haru
 ("run_hill", 2.0, 2.2, [
  ("N", "ポコは、走りました。水たまりをこえ、坂道をのぼり、丘の上へ。", "Poko chạy. Vượt qua những vũng nước, leo con dốc, lên tới đỉnh đồi.", {}),
 ]),
 ("haru_wait", 1.6, .6, [
  ("N", "軒先に、女の子がひとり、すわっていました。じっと、雨を見ています。", "Dưới mái hiên, một cô bé ngồi một mình, lặng lẽ ngắm mưa.", {"gap": 1.4}),
  ("PO", "あ、あのう……ハルちゃん、ですか？", "À, ừm... bạn là Haru phải không?", {}),
  ("HA", "わっ！ たぬきさんが、しゃべった！", "Á! Bạn lửng biết nói!", {}),
 ]),
 ("haru_talk", .5, .6, [
  ("PO", "あめふり郵便局の、ポコです。これ、ハルちゃんの手紙、ですよね？", "Tớ là Poko ở Bưu điện Ngày Mưa. Đây là thư của Haru đúng không?", {}),
  ("HA", "あっ……これ、わたしが、心の中で書いた手紙だ。", "A... đây là lá thư tớ viết ở trong lòng.", {"gap": .6}),
  ("PO", "だれに届けたらいいか、教えてほしいんです。雨が、やんじゃう前に。", "Tớ muốn biết phải giao cho ai. Trước khi mưa tạnh mất.", {"gap": .9}),
  ("HA", "わからないの。名前も、どこにいるのかも。……小さな、たぬきの子だったの。", "Tớ không biết. Cả tên, cả nơi ở. ...Đó là một bạn lửng nhỏ.", {"st": "Sad", "say": "わからないの。名前も、どこにいるのかも。小さな、たぬきの子だったの。"}),
  ("PO", "たぬき……？", "Lửng...?", {"say": "たぬき？", "gap": .4}),
  ("HA", "うん。でも、その子は、しゃべらなかったし、帽子も、かぶってなかったよ。", "Ừ. Nhưng bạn ấy không biết nói, cũng không đội mũ.", {}),
 ]),
 # ------------------------------------------------------------ flashback
 ("fb_storm", 2.2, .5, [
  ("HA", "一年前の、嵐の日。わたし、山で、道にまよっちゃったの。", "Một năm trước, vào ngày bão, tớ bị lạc đường trên núi.", {"st": "Sad"}),
  ("HA", "足をくじいて、さむくて、こわくて。ないてたら、小さな、たぬきの子が来たの。", "Tớ trẹo chân, vừa lạnh vừa sợ. Đang khóc thì một bạn lửng nhỏ tới.", {"st": "Sad"}),
 ]),
 ("fb_leaf", 1.2, 1.4, [
  ("HA", "その子ね、大きな葉っぱを、かさみたいに、さしてくれたの。じぶんは、びしょぬれなのに。", "Bạn ấy lấy một chiếc lá to che cho tớ như cái ô. Dù bản thân thì ướt sũng.", {}),
 ]),
 ("fb_bridge", .8, 1.2, [
  ("HA", "それから、ずっと前を歩いて、道を、おしえてくれた。つり橋の、ところまで。", "Rồi bạn ấy đi trước, chỉ đường cho tớ. Tới tận cây cầu treo.", {"gap": .7}),
  ("HA", "お母さんの声がして、わたし、走っていって……。ふりむいたら、もう、いなかった。", "Nghe tiếng mẹ, tớ chạy tới... Ngoảnh lại thì bạn ấy đã không còn ở đó.", {"st": "Sad", "gap": 1.0}),
  ("HA", "ありがとうって、言えなかったの。", "Tớ đã không kịp nói cảm ơn.", {"st": "Sad"}),
 ]),
 ("haru_after", 1.2, .6, [
  ("N", "ハルは、それから、雨がふるたびに、軒先で、あの子を待っていたのです。", "Từ đó, cứ mỗi khi mưa, Haru lại ngồi dưới hiên đợi bạn ấy.", {"gap": .8}),
  ("PO", "葉っぱの……かさ。", "Chiếc ô... bằng lá.", {"say": "葉っぱの、かさ。", "gap": .8}),
  ("N", "ポコの胸の奥で、なにかが、ちいさく、ゆれました。", "Sâu trong ngực Poko, có điều gì đó khẽ rung lên.", {"gap": .7}),
  ("PO", "さがしに行こう、ハルちゃん！ ぼく、届けたいんだ。この手紙。", "Đi tìm thôi, Haru! Tớ muốn giao lá thư này.", {}),
  ("HA", "……うん！", "...Ừ!", {"say": "うん！", "st": "Happy"}),
 ]),
 # ------------------------------------------------------------ forest
 ("forest", 2.0, 1.0, [
  ("N", "ふたりは、森の中へ、入っていきました。", "Hai bạn đi vào trong rừng.", {}),
  ("PO", "おーい！ たぬきくーん！", "Ơi! Bạn lửng ơi!", {}),
  ("HA", "たぬきさーん！ どこですかー！", "Bạn lửng ơi! Bạn ở đâu?", {"gap": 1.0}),
  ("N", "返事は、ありません。ただ、雨の音だけが、葉っぱをたたいていました。", "Không có tiếng đáp. Chỉ có tiếng mưa gõ trên lá.", {}),
 ]),
 ("fading", .8, .8, [
  ("PO", "ああっ、手紙が……すきとおってきた！", "Ôi, lá thư... đang trong suốt dần!", {"say": "ああっ！ 手紙が、すきとおってきた！", "gap": .6}),
  ("N", "雨が、やみかけているのです。", "Mưa sắp tạnh rồi.", {}),
 ]),
 # ------------------------------------------------------------ climax
 ("bridge_wind", 1.5, 0.525, [
  ("N", "つり橋に、さしかかった、そのとき。びゅう、と、強い風が吹きました。", "Đúng lúc tới cây cầu treo, một cơn gió mạnh ào tới.", {"gap": .3}),
  ("HA", "きゃあ！ かさが、とんじゃった！", "Á! Ô bay mất rồi!", {"st": "Surprise"}),
 ]),
 ("wet", .8, .6, [
  ("N", "つめたい雨が、ハルの肩を、ぬらします。ポコは、考えるより先に、動いていました。", "Mưa lạnh thấm ướt vai Haru. Poko hành động trước cả khi kịp nghĩ.", {}),
 ]),
 ("leaf_again", 2.6, 2.0, [
  ("PO", "だいじょうぶ。……これで、ぬれないよ。", "Không sao đâu. ...Thế này là không ướt nữa.", {"say": "だいじょうぶ。これで、ぬれないよ。", "sp": .9, "gap": 2.2}),
  ("HA", "……その、かさ。", "...Chiếc ô đó.", {"say": "その、かさ。", "gap": .6}),
 ]),
 ("memory", 1.0, 1.0, [
  ("N", "その瞬間。ポコの中で、あの日の雨の音が、よみがえりました。", "Khoảnh khắc ấy, tiếng mưa của ngày hôm đó sống lại trong Poko.", {"gap": .5}),
  ("N", "ないている女の子。大きな葉っぱ。ふるえる、小さな手。", "Cô bé đang khóc. Chiếc lá lớn. Bàn tay nhỏ run rẩy.", {"gap": .6}),
  ("N", "女の子を見送った、帰り道。ポコは川に落ち、流されて、すべてを、わすれてしまったのです。", "Sau khi tiễn cô bé, trên đường về, Poko rơi xuống sông, bị cuốn đi và quên hết tất cả.", {}),
 ]),
 ("reveal", 1.4, 1.2, [
  ("PO", "……ぼくだ。ぼくが、あの日の、たぬきだ。", "...Là tớ. Tớ chính là bạn lửng ngày hôm đó.", {"say": "ぼくだ。ぼくが、あの日の、たぬきだ。", "sp": .88, "gap": 1.2}),
  ("HA", "……ずっと、ずっと、さがしてたんだよ。", "...Tớ đã tìm cậu mãi, mãi đấy.", {"say": "ずっと、ずっと、さがしてたんだよ。", "st": "Sad", "sp": .92}),
 ]),
 ("letter_open", 1.4, 2.6, [
  ("N", "宛名のなかった封筒に、ゆっくりと、文字がうかびます。", "Trên phong bì trống tên, từng nét chữ từ từ hiện lên.", {"gap": 2.6}),
  ("HA", "葉っぱのかさ、ありがとう。いっしょにいてくれて、ありがとう。", "Cảm ơn cậu vì chiếc ô lá. Cảm ơn cậu đã ở bên tớ.", {"sp": .92, "gap": .8}),
  ("HA", "ずっと、言いたかったの。……ありがとう、ポコ。", "Tớ luôn muốn nói điều này. ...Cảm ơn cậu, Poko.", {"say": "ずっと、言いたかったの。ありがとう、ポコ。", "sp": .92, "gap": 1.0}),
  ("PO", "うん。……うん。ちゃんと、届いたよ。", "Ừ. ...Ừ. Thư đến nơi rồi.", {"say": "うん。うん。ちゃんと、届いたよ。", "sp": .9}),
 ]),
 ("rainbow", 2.0, 6.5, [
  ("N", "さいごの雨つぶが、ぽつりと落ちて、空が、ひらきました。", "Hạt mưa cuối cùng rơi xuống, và bầu trời mở ra.", {}),
 ]),
 # ------------------------------------------------------------ epilogue
 ("epi_office", 1.6, .8, [
  ("PO", "局長！ 届けました！ さいごの一通！", "Trưởng bưu cục! Cháu giao xong rồi! Lá cuối cùng!", {"say": "局長！ 届けました！ さいごの、いっつう！"}),
  ("KY", "うむ。宛先のない手紙はな、届くべき相手が持つと、あたたかくなるんだ。", "Ừm. Thư không địa chỉ, khi nằm trong tay đúng người nhận, sẽ ấm lên.", {}),
  ("PO", "ええっ！ 局長、知ってたんですか？", "Hả! Trưởng bưu cục biết từ trước ạ?", {}),
  ("KY", "さあて。どうだったかな。ケロケロ。", "Ai mà biết được nhỉ. Ộp ộp.", {}),
 ]),
 ("epi_walk", 1.6, 1.6, [
  ("N", "それから、雨の日になると、丘の道を、ふたつの葉っぱのかさが、なかよく、ならんで歩くようになりました。", "Từ đó, cứ đến ngày mưa, trên con đường đồi lại có hai chiếc ô lá sánh bước bên nhau.", {}),
 ]),
 ("epi_window", 1.4, 1.5, [
  ("N", "言えなかった言葉は、消えてしまうわけでは、ありません。", "Những lời chưa nói ra không hề biến mất.", {"gap": .7}),
  ("N", "雨つぶになって、いつか、だれかの窓を、そっと、たたきます。", "Chúng hóa thành hạt mưa, một ngày nào đó khẽ gõ lên cửa sổ của ai đó.", {"gap": 1.4}),
  ("N", "でも、もし、その人が、いま、そばにいるのなら。", "Nhưng nếu người ấy đang ở ngay bên bạn,", {"gap": .9}),
  ("N", "雨を待たずに、あなたの声で、届けてあげてください。", "thì đừng đợi mưa, hãy trao lời ấy bằng chính giọng nói của bạn.", {}),
 ]),
 ("closing", 1.2, 2.0, [
  ("N", "あめふり郵便局。今日の配達は、これで、おしまいです。", "Bưu điện Ngày Mưa. Việc giao thư hôm nay đến đây là hết.", {}),
 ]),
 ("credits", 20.0, 0, []),
]

# who -> (display name, model, default style, style weight, length scale, pitch shift in semitones)
CAST = {
 "N":  ("ナレーター", "ami", "よふかし", 1.0, 1.10, 0),
 "PO": ("ポコ", "amitaro", "Neutral", 1.0, 1.00, 2.5),
 "KY": ("局長", "M2", "Neutral", 1.0, 1.08, -1.5),
 "HA": ("ハル", "F2", "Neutral", 1.0, 1.04, 2.5),
 "GE": ("ゲンさん", "M1", "Neutral", 1.0, 1.12, -1.5),
 "TO": ("トメさん", "F1", "Happy", 1.0, 1.08, -1.0),
 "MI": ("ミケ", "F1", "Neutral", 1.0, 1.00, 4.0),
 "YU": ("ユウタ", "M1", "Surprise", 1.0, .98, 4.0),
}
CHAPTERS = [("village", "雨の日だけの郵便局"), ("office_wide", "ポコの、はじめての配達"), ("town_walk", "言葉は、あかりみたい"), ("last_letter", "宛名のない手紙"), ("haru_wait", "丘の上のハル"), ("fb_storm", "一年前の、嵐の日"), ("forest", "たぬきの子をさがして"), ("leaf_again", "葉っぱのかさ"), ("rainbow", "雨あがり"), ("epi_office", "エピローグ")]
