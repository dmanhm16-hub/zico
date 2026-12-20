# -*- coding: utf-8 -*-
"""Kịch bản: mỗi câu thoại = một shot (giữ nguyên câu chữ bản len 2D).

text : phụ đề; phần trong *...* hiện thành chữ nhấn (serif nghiêng, to).
speak: văn bản đưa vào giọng đọc (mặc định = text bỏ dấu *).
sfx  : [(thời điểm, tên, âm lượng)]; thời điểm = giây trong shot, "0.5d" = 50% độ dài shot,
       "-2.2" = 2,2 s trước khi hết shot.
tail : thời gian dư sau câu thoại (giây).
"""

LINES = [
    {'text': 'Ông ngoại tôi có một đám thợ *kỳ cục lắm*.', 'sfx': [(0.1, 'buzz', 0.6)]},
    {'text': 'Làm từ sáng tới tối, không lương, không nghỉ.', 'sfx': [(0.2, 'buzz', 0.45)]},
    {'text': 'Ai lại gần là bị đánh *sưng mặt*.', 'sfx': [(0.6, 'buzz', 0.8), ('0.55d', 'boing', 0.9)]},
    {'text': 'Vậy mà mỗi mùa, tụi nó còn nộp cho ông *mấy lít vàng*.', 'sfx': [('0.62d', 'ding', 0.7)]},
    {'text': 'Tôi là Mão,', 'sfx': [(0.05, 'pop', 0.5)], 'tail': 0.25},
    {'text': 'còn đám thợ của ông ngoại là *ong mật*.', 'sfx': [(0.05, 'pop', 0.7), (0.2, 'buzz', 0.7)]},
    {'text': 'Muốn ong tới làm, trước hết phải *gác kèo*.', 'sfx': [('0.80d', 'thud', 0.9)]},
    {'text': 'Kèo là một khúc cây tràm thẳng,', 'sfx': [(0.1, 'steps', 0.5)]},
    {'text': 'gác nghiêng nghiêng giữa khoảng trống trong rừng.', 'sfx': [('0.45d', 'thud', 0.8)]},
    {'text': 'Cao vừa tầm đầu, có bóng mát, có đường cho ong bay ra bay vô.', 'sfx': [('0.6d', 'buzz', 0.5)]},
    {'text': 'Xong rồi đi bắt ong về thả hả?', 'sfx': [(0.2, 'whoosh', 0.5), ('0.6d', 'whoosh', 0.4)]},
    {'text': '*Hổng có!*', 'speak': 'Hổng có!', 'sfx': [(0.1, 'thud', 0.9)], 'tail': 0.3},
    {'text': 'Ong đi kiếm chỗ ở, thấy kèo vừa ý là tự bu lại làm tổ.', 'sfx': [(0.2, 'buzz', 0.7), (1.6, 'buzz', 0.5)]},
    {'text': 'Bông tràm nở trắng rừng, khỏi cần ai cho ăn.', 'sfx': [(0.4, 'buzz', 0.35)]},
    {'text': 'Chừng hai chục ngày, tổ đã *nặng trĩu mật*.', 'sfx': [(0.1, 'pop', 0.6), ('0.33d', 'pop', 0.6), ('0.9d', 'ding', 0.7)]},
    {'text': 'Giờ tới khúc *ăn ong*.', 'sfx': [(0.0, 'whoosh', 0.6)], 'tail': 0.2},
    {'text': 'Ông ngoại đốt bó un, khói bay mù mịt, ong dạt qua một bên.', 'sfx': [(0.4, 'whoosh', 0.6), (1.0, 'buzz', 0.7)]},
    {'text': 'Ông chỉ cắt cái ngọn chứa mật,', 'sfx': [('0.45d', 'snip', 0.9), ('0.75d', 'snip', 0.8)]},
    {'text': 'còn phần ổ nuôi ong con thì chừa lại.', 'sfx': [(0.3, 'buzz', 0.35)]},
    {'text': 'Có vậy ong mới làm tiếp, một kèo ăn được *mấy lần*.', 'sfx': [(0.3, 'buzz', 0.6)]},
    {'text': 'Một tổ lớn cho mấy lít mật,', 'sfx': [(0.3, 'pour', 0.7)]},
    {'text': 'mật ong rừng tràm bán *mấy trăm ngàn* một lít.', 'sfx': [('0.5d', 'coin', 0.6), ('0.62d', 'coin', 0.5), ('0.74d', 'coin', 0.5)]},
    {'text': 'Nhưng mà làm chủ thợ *đâu có sướng*.', 'sfx': [('0.6d', 'sigh', 0.6)]},
    {'text': 'Mùa khô phải canh cháy rừng,', 'sfx': [(0.1, 'whoosh', 0.6), ('0.5d', 'splash', 0.6)]},
    {'text': 'mưa dầm thì ong bỏ đi,', 'sfx': [(0.0, 'rain', 0.6)]},
    {'text': 'vụng tay là bị chích sưng như *cái bánh bao*.', 'sfx': [(0.3, 'buzz', 0.7), ('0.35d', 'boing', 0.9)]},
    {'text': 'Mật thì bán, sáp ong đem nấu,', 'sfx': [(0.1, 'pop', 0.6), ('0.5d', 'pop', 0.6)]},
    {'text': 'nhộng ong bà ngoại rang lá chanh *thơm điếc mũi*.', 'sfx': [(0.2, 'sizzle', 0.45)]},
    {'text': '*Không bỏ thứ gì hết.*', 'speak': 'Không bỏ thứ gì hết.', 'sfx': [(0.05, 'pop', 0.5), (0.3, 'pop', 0.5), (0.55, 'pop', 0.5)]},
    {'text': 'Ông ngoại nói: mình không có bắt nó, mình chỉ mời nó.'},
    {'text': 'Lấy vừa đủ, chừa đường sống, năm sau nó còn về.'},
    {'text': 'Tôi nghe xong, đem một cây kèo gác ngay trên bàn học.', 'sfx': [('0.55d', 'thud', 0.6)]},
    {'text': 'Ông ngoại hỏi: mày gác cái gì đó?', 'sfx': [(0.05, 'steps', 0.6)]},
    {'text': 'Dạ, con gác thử, coi có ai tới *làm bài tập giùm* không.',
     'sfx': [('-2.4', 'buzz', 0.8), ('-1.1', 'boing', 0.8)], 'tail': 2.6},
]
