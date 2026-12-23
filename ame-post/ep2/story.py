# -*- coding: utf-8 -*-
"""『あめふり郵便局』第二話「サンタさんへ、ありがとう」. Same format as ../story.py"""
Z = "Sad"
SHOTS = [
 ("village", 3.0, .6, [
  ("N", "雨の日にだけひらく、ふしぎな郵便局があります。", "Có một bưu điện kỳ lạ chỉ mở cửa vào những ngày mưa.", {"gap": .9}),
  ("N", "でも、一年にいちどだけ。雪の夜に、ひらく日があるのです。", "Nhưng mỗi năm có một lần, nó mở cửa vào một đêm tuyết.", {"gap": .9, "say": "でも、いちねんに、いちどだけ。雪の夜に、ひらく日があるのです。"}),
 ]),
 ("tree", .8, .6, [
  ("N", "それは、クリスマス・イブ。", "Đó là đêm Giáng sinh.", {"gap": .8, "say": "それは、クリスマスイブ。"}),
  ("N", "雪も、もとをたどれば、雨のなかま。空からおりてくる、だれかの、言葉なのです。", "Tuyết vốn cũng là bạn của mưa. Cũng là lời của ai đó, từ trên trời rơi xuống.", {}),
 ]),
 ("title", 7.0, 0, []),
 # ---------------------------------------------------------- the sleepy postmaster
 ("office_tree", 1.4, .3, [
  ("PO", "局長！ できました！ クリスマスツリー！", "Trưởng bưu cục! Xong rồi ạ! Cây thông Noel!", {}),
  ("KY", "うむ。きれい……だ……。ぐう。", "Ừm. Đẹp... lắm... Khò...", {"say": "うむ、きれいだ。ぐう。", "sp": .88, "gap": .6}),
  ("HA", "局長さん、立ったまま寝てる！", "Trưởng bưu cục đứng mà ngủ kìa!", {"st": "Surprise"}),
  ("KY", "はっ！ 寝ておらん。寝ておらんぞ。", "Hả! Ta không ngủ. Không hề ngủ nhé.", {}),
 ]),
 ("office_sleepy", .7, .8, [
  ("N", "カエルの局長は、冬になると、ねむくて、ねむくて、しかたがありません。", "Trưởng bưu cục là ếch, nên cứ đến mùa đông là buồn ngủ không chịu nổi.", {"gap": .6}),
  ("KY", "今年こそは。今年こそは、朝まで、起きておるのだ。", "Năm nay nhất định... nhất định phải thức tới sáng.", {}),
  ("PO", "どうして、そんなに？", "Sao phải cố thế ạ?", {"gap": .8}),
  ("KY", "……ないしょだ。", "...Bí mật.", {"say": "ないしょだ。"}),
 ]),
 # ---------------------------------------------------------- the flood of letters
 ("flood", 1.0, .8, [
  ("N", "そのときです。", "Đúng lúc đó.", {"gap": 1.5}),
  ("PO", "わあっ！ 手紙が、とまらない！", "Oa! Thư cứ tới mãi không ngừng!", {"gap": 1.0}),
  ("N", "一通、十通、百通。雪のつぶが、つぎつぎと、手紙に変わっていきます。", "Một lá, mười lá, trăm lá. Những bông tuyết lần lượt hóa thành thư.", {"say": "いっつう、じゅっつう、ひゃくつう。雪のつぶが、つぎつぎと、手紙に変わっていきます。"}),
 ]),
 ("same_name", .8, 1.2, [
  ("HA", "見て、ポコ！ 宛名が、ぜんぶ、おんなじ！", "Nhìn này Poko! Tên người nhận giống hệt nhau hết!", {"gap": 1.0}),
  ("HA", "これも、これも、サンタさん宛てだよ！", "Lá này, lá này nữa, đều gửi cho ông già Noel!", {"say": "これも、これも、サンタさん、あてだよ！"}),
 ]),
 ("read_yuta", 1.2, .5, [
  ("YU", "サンタさん。くまのぬいぐるみ、ありがとう。いまも、いっしょに寝てるよ。", "Ông già Noel ơi, cảm ơn ông về chú gấu bông. Giờ cháu vẫn ngủ cùng nó.", {"st": "Happy", "sw": .6}),
 ]),
 ("read_tome", .9, .5, [
  ("TO", "六十年前の、赤いてぶくろ。あったかかったわ。ありがとう。", "Đôi găng tay đỏ sáu mươi năm trước. Ấm lắm. Cảm ơn ông.", {"say": "ろくじゅうねん前の、赤いてぶくろ。あったかかったわ。ありがとう。"}),
 ]),
 ("read_gen", .9, 1.0, [
  ("GE", "木の船、ありがとうよ。おれは、漁師になったぞ。", "Cảm ơn ông về chiếc thuyền gỗ. Tôi đã thành ngư dân rồi đấy.", {}),
 ]),
 ("why", .6, .9, [
  ("HA", "みんな、ありがとうって、書いてある。", "Mọi người đều viết lời cảm ơn.", {"gap": .7}),
  ("KY", "そりゃあ、そうさ。サンタが来るのは、いつも、みんなが、眠っているあいだだ。", "Phải rồi. Ông già Noel luôn đến khi mọi người đang ngủ.", {"gap": .7}),
  ("KY", "だから、だれも、言えんのだ。ありがとうを。", "Nên chẳng ai nói được lời cảm ơn cả.", {"say": "だから、だれも、いえんのだ。ありがとうを。"}),
 ]),
 ("frozen", .5, .7, [
  ("PO", "届けなきゃ！ サンタさんに！", "Phải giao thôi! Cho ông già Noel!", {"gap": .7}),
  ("KY", "サンタに会えるのは、今夜だけだ。朝になれば、手紙は、とけてしまうぞ。", "Chỉ đêm nay mới gặp được ông ấy. Sáng ra là thư tan mất đấy.", {"gap": .8}),
  ("KY", "それと、これも、たのむ。", "Và nhờ các cháu cả cái này nữa.", {"gap": .9}),
  ("N", "局長が、引き出しの奥から出したのは、こおりついた、古い手紙でした。", "Thứ ông lấy từ tận trong ngăn kéo là một lá thư cũ đã đóng băng.", {}),
 ]),
 ("frozen_cu", .5, .5, [
  ("PO", "つめたい！ こおってて、名前が読めないや。", "Lạnh quá! Đóng băng rồi, không đọc được tên.", {"gap": .6}),
  ("KY", "長いあいだ、言えなかった言葉は、そうやって、こおってしまう、のだ……。ぐう。", "Những lời quá lâu không nói ra... sẽ đóng băng như thế... đấy... Khò...", {"sp": .88, "say": "長いあいだ、言えなかった言葉は、そうやって、こおってしまう、のだ。ぐう。", "gap": .5}),
  ("HA", "寝ちゃった。", "Ngủ mất rồi.", {}),
 ]),
 # ---------------------------------------------------------- the search
 ("sled", 2.6, 1.2, [
  ("N", "ふたりは、手紙をそりにつんで、雪の町へ、とびだしました。", "Hai bạn chất thư lên xe trượt, lao ra phố tuyết.", {"gap": .6}),
  ("PO", "サンタさーん！", "Ông già Noel ơi!", {"gap": .3}),
  ("HA", "サンタさーん！ どこですかー！", "Ông già Noel ơi! Ông ở đâu?", {}),
 ]),
 ("roofs", .8, 1.0, [
  ("N", "屋根の上にも、えんとつの中にも、サンタの姿は、ありません。", "Trên mái nhà, trong ống khói, chẳng thấy bóng ông đâu.", {"gap": .8}),
  ("N", "時計の針は、もうすぐ、夜明けです。", "Kim đồng hồ đã sắp chỉ bình minh.", {}),
 ]),
 # ---------------------------------------------------------- Santa on the hill
 ("santa_alone", 2.4, .8, [
  ("N", "そのころ。町はずれの、丘の上。もみの木の下に、赤い服のおじいさんが、すわっていました。", "Lúc ấy, trên ngọn đồi ngoài thị trấn, dưới cây linh sam, có một ông cụ áo đỏ đang ngồi.", {"gap": 1.0}),
  ("SA", "やれやれ。今年も、これで、おしまいか。", "Chà chà. Năm nay thế là xong.", {}),
 ]),
 ("santa_doubt", .8, 1.6, [
  ("SA", "なあ、ソラ。わしは、ちゃんと、よろこんで、もらえておるのかな。", "Này Sora. Không biết mọi người có thật sự vui không nhỉ.", {"gap": .9}),
  ("SA", "窓のむこうは、いつも、寝顔ばかりだ。笑った顔を、わしは、いちども、見たことがない。", "Sau ô cửa lúc nào cũng chỉ là những gương mặt ngủ. Ta chưa từng thấy ai cười một lần nào.", {"gap": 1.4}),
  ("SA", "……そろそろ、引退かのう。", "...Có lẽ đến lúc nghỉ hưu rồi.", {"say": "そろそろ、引退かのう。", "st": Z}),
 ]),
 ("found", .8, .5, [
  ("PO", "サンタさん！ みつけた！", "Ông già Noel! Tìm thấy rồi!", {"gap": .6}),
  ("SA", "おや。見つかってしまったか。子どもは、寝ている時間だよ。", "Ồ, bị tìm thấy mất rồi. Giờ này trẻ con phải ngủ chứ.", {}),
  ("PO", "あめふり郵便局です！ お手紙を、届けにきました！", "Bưu điện Ngày Mưa đây ạ! Cháu đến giao thư!", {}),
 ]),
 ("not_wish", .4, .8, [
  ("SA", "わしに？ お願いの手紙なら、もう、ぜんぶ読んだがのう。", "Cho ta à? Thư xin quà thì ta đọc hết cả rồi mà.", {}),
  ("HA", "ううん。お願いじゃないの。読んでみて。", "Không phải thư xin quà đâu. Ông đọc thử đi.", {}),
 ]),
 # ---------------------------------------------------------- light
 ("read_santa", 1.6, .8, [
  ("SA", "サンタさん、ありがとう。……これも。これも。みんな……。", "\"Cảm ơn ông già Noel.\" ...Lá này cũng vậy. Lá này nữa. Tất cả...", {"say": "サンタさん、ありがとう。これも。これも。みんな。", "sp": .88}),
 ]),
 ("tree_light", 1.8, 5.0, [
  ("N", "手紙は、ひとつ、またひとつと、光になって、もみの木に、ともりました。", "Từng lá, từng lá thư hóa thành ánh sáng, thắp lên cây linh sam.", {"gap": 2.4}),
  ("N", "光の中に、みんなの、笑った顔が、うかんでいます。", "Trong ánh sáng hiện lên gương mặt tươi cười của mọi người.", {}),
 ]),
 ("santa_cry", .6, 1.4, [
  ("SA", "そうか。みんな、こんなふうに、笑って、おったのか。", "Ra vậy. Mọi người đã cười như thế này sao.", {"st": Z, "sp": .9}),
 ]),
 # ---------------------------------------------------------- the frozen letter
 ("melt", .8, 1.2, [
  ("PO", "サンタさん。もう一通、あるんです。でも、こおっちゃってて。", "Ông ơi, còn một lá nữa ạ. Nhưng nó đóng băng mất rồi.", {"say": "サンタさん。もういっつう、あるんです。でも、こおっちゃってて。", "gap": .9}),
  ("N", "サンタが、大きな両手で、そっとつつむと。氷は、ゆっくりと、とけていきました。", "Ông nhẹ nhàng ủ lá thư trong đôi bàn tay lớn. Băng từ từ tan ra.", {}),
 ]),
 ("fb_alone", 2.0, .7, [
  ("KY", "サンタさんへ。わたしは、ひとりぼっちの、雨がえるでした。", "Gửi ông già Noel. Tôi từng là một chú ếch mưa cô độc.", {"sp": .92, "gap": .9}),
  ("KY", "だれかの役に、立ちたい。それが、わたしの、たったひとつの、願いでした。", "Tôi muốn có ích cho ai đó. Đó là điều ước duy nhất của tôi.", {"sp": .92}),
 ]),
 ("fb_gift", 1.2, 1.2, [
  ("KY", "あの冬の夜。あなたは、眠るわたしの枕もとに、ぼうしを、ひとつ、置いてくれた。", "Đêm đông ấy, ông đã đặt bên gối tôi, lúc tôi đang ngủ, một chiếc mũ.", {"sp": .92}),
 ]),
 ("fb_open", 1.0, 1.0, [
  ("KY", "そのぼうしで、わたしは、郵便局を、はじめたのです。", "Với chiếc mũ ấy, tôi đã mở bưu điện này.", {"sp": .92, "gap": .9}),
  ("KY", "毎年、起きて待とうとするのに、カエルは、どうしても、眠ってしまう。", "Năm nào tôi cũng cố thức đợi ông, mà ếch thì cứ ngủ quên mất.", {"sp": .92}),
 ]),
 ("letter_end", 1.0, 1.0, [
  ("KY", "だから、ここに、書きます。ありがとう。", "Vì vậy tôi viết ở đây. Cảm ơn ông.", {"sp": .88, "gap": 1.4}),
  ("PO", "局長の……手紙だったんだ。", "Hóa ra là thư của trưởng bưu cục.", {"say": "局長の、手紙だったんだ。", "gap": .5}),
  ("HA", "だから、起きていたかったんだね。", "Nên ông ấy mới muốn thức đến thế.", {"st": Z}),
 ]),
 ("board", .8, .4, [
  ("SA", "さあ、乗りなさい。もう一軒、行くところが、できた。", "Nào, lên xe đi. Ta có thêm một nhà phải ghé rồi.", {"say": "さあ、乗りなさい。もういっけん、行くところが、できた。"}),
 ]),
 ("fly", 3.0, 2.6, [
  ("PO", "わあーっ！ とんでるー！", "Oaaa! Đang bay kìa!", {"gap": .8}),
  ("HA", "町が、星空みたい！", "Thị trấn trông như bầu trời sao!", {"st": "Happy"}),
 ]),
 # ---------------------------------------------------------- thank you
 ("asleep", 1.6, .6, [
  ("SA", "よく、眠っておるな。あのときと、おんなじ顔だ。", "Ngủ ngon quá. Vẫn gương mặt y như ngày ấy.", {"gap": 1.0}),
  ("N", "サンタは、いつものように、そっと、帰ろうとしました。", "Như mọi lần, ông già Noel định lặng lẽ ra về.", {}),
 ]),
 ("wake", .3, .3, [
  ("PO", "だめーっ！ 局長！ 起きて！ 起きてください！", "Không được! Trưởng bưu cục! Dậy đi! Dậy đi ạ!", {}),
  ("KY", "んん……。あと、五分……。", "Ưm... năm phút nữa thôi...", {"say": "んん。あと、ごふん。", "sp": .85}),
  ("HA", "局長さん！ サンタさんだよ！", "Trưởng bưu cục ơi! Ông già Noel đấy!", {"st": "Surprise"}),
 ]),
 ("face", 1.8, .5, [
  ("N", "局長は、口をぱくぱくさせるばかりで、声が、出ません。", "Trưởng bưu cục cứ mấp máy miệng mà không nói thành lời.", {"gap": 1.6}),
  ("KY", "あ……。ありがとう、ございました。", "C... cảm ơn ông ạ.", {"say": "あ、ありがとう、ございました。", "sp": .82, "gap": .9}),
  ("KY", "ずっと、ずっと、あなたに、言いたかった。", "Tôi đã muốn nói với ông từ rất, rất lâu rồi.", {"sp": .85, "st": Z, "sw": .6}),
 ]),
 ("answer", 1.0, 1.6, [
  ("SA", "こちらこそ。すてきな郵便局を、つくってくれて、ありがとう。", "Ta mới phải cảm ơn. Cảm ơn cháu đã dựng nên bưu điện tuyệt vời này.", {"sp": .93, "gap": 1.1}),
  ("SA", "引退は、やめじゃ。来年も、さ来年も、配りにくるよ。", "Không nghỉ hưu nữa. Năm sau, năm sau nữa, ta vẫn sẽ đến phát quà.", {"st": "Happy", "sw": .7}),
 ]),
 # ---------------------------------------------------------- morning
 ("dawn", 2.4, 2.6, [
  ("N", "夜が明けて、雪が、やみました。", "Trời sáng, và tuyết ngừng rơi.", {}),
 ]),
 ("morning", 1.2, 1.2, [
  ("PO", "わあ！ おそろいの、長ぐつだ！", "Oa! Đôi ủng giống nhau này!", {}),
  ("HA", "これで、雨の日も、雪の日も、へっちゃらだね！", "Thế này thì ngày mưa hay ngày tuyết đều chẳng ngại nữa!", {"st": "Happy"}),
  ("KY", "ぐう……。ぐう……。", "Khò... khò...", {"say": "ぐう。ぐう。", "sp": .8, "gap": .5}),
  ("PO", "ふふ。おやすみなさい、局長。", "Hì hì. Chúc ngủ ngon, trưởng bưu cục.", {"sp": .92}),
 ]),
 ("epi_window", 1.4, 1.4, [
  ("N", "おくりものは、いつも、眠っているあいだに、届きます。", "Món quà luôn đến khi ta đang ngủ.", {"gap": 1.0}),
  ("N", "だから、だれの心の中にも、言えなかったありがとうが、きっと、ひとつ。", "Nên trong lòng ai cũng có một lời cảm ơn chưa kịp nói.", {"gap": 1.4}),
  ("N", "今夜、眠るまえに、そっと、つぶやいてみませんか。", "Đêm nay, trước khi ngủ, bạn hãy thử khẽ nói ra nhé.", {"gap": 1.0}),
  ("N", "だいじょうぶ。ちゃんと、届けますから。", "Đừng lo. Chúng tôi sẽ giao đến nơi.", {}),
 ]),
 ("closing", 1.2, 2.2, [
  ("N", "あめふり郵便局。今日の配達は、これで、おしまいです。", "Bưu điện Ngày Mưa. Việc giao thư hôm nay đến đây là hết.", {"gap": .8}),
  ("PO", "メリークリスマス！", "Giáng sinh vui vẻ!", {}),
 ]),
 ("credits", 20.0, 0, []),
]
CAST = {
 "N":  ("ナレーター", "ami", "よふかし", 1.0, 1.10, 0),
 "PO": ("ポコ", "amitaro", "Neutral", 1.0, 1.00, 2.5),
 "KY": ("局長", "M2", "Neutral", 1.0, 1.08, -1.5),
 "HA": ("ハル", "F2", "Neutral", 1.0, 1.04, 2.5),
 "SA": ("サンタ", "M1", "Neutral", 1.0, 1.16, -3.0),
 "GE": ("ゲンさん", "M1", "Neutral", 1.0, 1.10, -.5),
 "TO": ("トメさん", "F1", "Happy", 1.0, 1.08, -1.0),
 "YU": ("ユウタ", "M1", "Happy", 1.0, .98, 4.0),
}
CHAPTERS = [("village", "雪の夜の郵便局"), ("office_tree", "ねむたい局長"), ("flood", "とまらない手紙"), ("frozen", "こおりついた手紙"), ("sled", "サンタさん、どこ？"), ("santa_alone", "丘の上のサンタ"), ("read_santa", "みんなの、笑った顔"), ("melt", "いちばん古い、ありがとう"), ("asleep", "もう一軒"), ("dawn", "クリスマスの朝")]
