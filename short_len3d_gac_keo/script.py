# -*- coding: utf-8 -*-
"""Kịch bản bản 2 (~100 s, theo công thức 9 bước của video mẫu, lời kể miền Tây của Mão).

text : phụ đề; phần trong *...* hiện thành chữ nhấn (serif nghiêng, to).
speak: văn bản đưa vào giọng đọc (mặc định = text bỏ dấu *).
sfx  : [(thời điểm, tên, âm lượng)]; thời điểm = giây trong shot, "0.5d" = 50% độ dài shot,
       "-2.2" = 2,2 s trước khi hết shot.
tail : thời gian dư sau câu thoại (giây).
drop : True = tắt nhạc nền ~0,45 s ở đầu câu để nhấn (như video mẫu).
"""

LINES = [
    # 1. Câu móc (hook) dạng đố
    {'text': 'Ông ngoại tui có một đám thợ *kỳ cục lắm*.', 'sfx': [(0.1, 'buzz', 0.6)]},
    {'text': 'Làm từ sáng tới tối, không lương, không nghỉ.', 'sfx': [(0.2, 'buzz', 0.45)]},
    {'text': 'Ai lại gần là bị đánh *sưng mặt*.', 'sfx': [(0.6, 'buzz', 0.8), ('0.55d', 'boing', 0.9)]},
    {'text': 'Vậy mà mỗi mùa, tụi nó còn nộp cho ông *mấy lít vàng*.', 'sfx': [('0.62d', 'ding', 0.7)]},
    # 2. Giới thiệu "Tui là..., còn ... là ..."
    {'text': 'Tui là Mão,', 'sfx': [(0.05, 'pop', 0.5)], 'tail': 0.15},
    {'text': 'còn đám thợ của ông ngoại là *ong mật*.', 'sfx': [(0.05, 'pop', 0.7), (0.2, 'buzz', 0.7)]},
    {'text': 'Nhà tui ở mé rừng tràm, sát bên con kênh.', 'sfx': [(0.1, 'water', 0.5)]},
    {'text': 'Sáng nào ông cũng chống xuồng vô rừng thăm thợ.', 'sfx': [('0.3d', 'splash', 0.35), ('0.75d', 'splash', 0.3)]},
    # 3. Các bước làm
    {'text': 'Muốn ong tới làm, trước hết phải *gác kèo*.', 'sfx': [('0.80d', 'thud', 0.9)]},
    {'text': 'Kèo là một khúc cây tràm thẳng,', 'sfx': [(0.1, 'steps', 0.5)]},
    {'text': 'gác nghiêng nghiêng giữa khoảng trống trong rừng.', 'sfx': [('0.45d', 'thud', 0.8)]},
    {'text': 'Cao vừa tầm đầu, có bóng mát, có đường cho ong bay ra bay vô.', 'sfx': [('0.6d', 'buzz', 0.5)]},
    {'text': 'Ông nói gác kèo cũng giống *cất nhà cho thuê*.', 'sfx': [('0.5d', 'pop', 0.6)]},
    {'text': 'Nhà đẹp thì khách mới tới.', 'sfx': [(0.3, 'buzz', 0.6), ('0.7d', 'ding', 0.5)]},
    # 4. Câu hỏi bẫy
    {'text': 'Xong rồi đi bắt ong về thả hả?', 'sfx': [(0.2, 'whoosh', 0.5), ('0.6d', 'whoosh', 0.4)]},
    {'text': '*Hổng có!*', 'speak': 'Hổng có!', 'sfx': [(0.1, 'thud', 0.9)], 'tail': 0.25, 'drop': True},
    {'text': 'Ong đi kiếm chỗ ở, thấy kèo vừa ý là tự bu lại làm tổ.', 'sfx': [(0.2, 'buzz', 0.7), (1.6, 'buzz', 0.5)]},
    {'text': 'Bông tràm nở trắng rừng, khỏi cần ai cho ăn.', 'sfx': [(0.4, 'buzz', 0.35)]},
    {'text': 'Chừng hai chục ngày, tổ đã *nặng trĩu mật*.', 'sfx': [(0.1, 'pop', 0.6), ('0.33d', 'pop', 0.6), ('0.9d', 'ding', 0.7)]},
    # 5. Thu hoạch
    {'text': 'Giờ tới khúc *ăn ong*.', 'sfx': [(0.0, 'whoosh', 0.6)], 'tail': 0.15},
    {'text': 'Ông ngoại đốt bó un, khói bay mù mịt, ong dạt qua một bên.', 'sfx': [(0.4, 'whoosh', 0.6), (1.0, 'buzz', 0.7)]},
    {'text': 'Khói chỉ làm ong lừ đừ, chứ *hổng có chết*.', 'sfx': [(0.3, 'buzz', 0.4), ('0.6d', 'boing', 0.5)]},
    {'text': 'Ông chỉ cắt cái ngọn chứa mật,', 'sfx': [('0.45d', 'snip', 0.9), ('0.75d', 'snip', 0.8)]},
    {'text': 'còn phần ổ nuôi ong con thì chừa lại.', 'sfx': [(0.3, 'buzz', 0.35)]},
    {'text': 'Có vậy ong mới làm tiếp, một kèo ăn được *mấy lần*.', 'sfx': [(0.3, 'buzz', 0.6)]},
    {'text': 'Mật vắt ra vàng óng, thơm mùi bông tràm.', 'sfx': [(0.2, 'pour', 0.7)]},
    # 6. Tiền
    {'text': 'Một tổ lớn cho mấy lít mật,', 'sfx': [(0.3, 'pour', 0.6)]},
    {'text': 'mật ong rừng tràm bán *mấy trăm ngàn* một lít.', 'sfx': [('0.5d', 'coin', 0.6), ('0.62d', 'coin', 0.5), ('0.74d', 'coin', 0.5)]},
    {'text': 'Nghe sướng hả?', 'sfx': [(0.1, 'pop', 0.5)], 'tail': 0.1},
    # 7. "Đâu có sướng"
    {'text': 'Nhưng mà làm chủ thợ *đâu có sướng*.', 'sfx': [('0.6d', 'sigh', 0.6)]},
    {'text': 'Mùa khô phải canh cháy rừng,', 'sfx': [(0.1, 'whoosh', 0.6), ('0.5d', 'splash', 0.6)]},
    {'text': 'mưa dầm thì ong bỏ đi,', 'sfx': [(0.0, 'rain', 0.6)]},
    {'text': 'vụng tay là bị chích sưng như *cái bánh bao*.', 'sfx': [(0.3, 'buzz', 0.7), ('0.35d', 'boing', 0.9)]},
    {'text': 'Tui bị một lần, ba ngày *hổng mở mắt nổi*.', 'sfx': [('0.3d', 'boing', 0.6)]},
    # 8. Không bỏ thứ gì
    {'text': 'Mật thì bán, sáp ong đem nấu,', 'sfx': [(0.1, 'pop', 0.6), ('0.5d', 'pop', 0.6)]},
    {'text': 'nhộng ong bà ngoại rang lá chanh *thơm điếc mũi*.', 'sfx': [(0.2, 'sizzle', 0.45)]},
    {'text': '*Không bỏ thứ gì hết.*', 'speak': 'Không bỏ thứ gì hết.', 'sfx': [(0.05, 'pop', 0.5), (0.3, 'pop', 0.5), (0.55, 'pop', 0.5)]},
    # 9. Lời ông ngoại + câu chốt hài
    {'text': 'Ông ngoại nói: mình không có bắt nó, mình chỉ mời nó.'},
    {'text': 'Lấy vừa đủ, chừa đường sống, năm sau nó còn về.'},
    {'text': 'Tui nghe xong, đem một cây kèo gác ngay trên bàn học.', 'sfx': [('0.4d', 'thud', 0.6)]},
    {'text': 'Ông ngoại hỏi: mày gác cái gì đó?', 'sfx': [(0.05, 'steps', 0.6)]},
    {'text': 'Dạ, con gác thử, coi có ai tới *làm bài tập giùm* không.',
     'sfx': [('-2.4', 'buzz', 0.8), ('-1.1', 'boing', 0.8)], 'tail': 2.4, 'drop_at': -1.15},
]
