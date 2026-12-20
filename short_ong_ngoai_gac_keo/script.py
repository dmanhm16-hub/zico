# -*- coding: utf-8 -*-
"""Kịch bản: "Ông ngoại tôi có một đám thợ không lương" (nghề gác kèo ong, rừng tràm U Minh).

Theo công thức của các video mẫu trong thư mục "mẫu len":
  1. Hook đố vui, miêu tả kỳ cục để người xem đoán sai
  2. Lật bài: "Tôi là ..., còn ... của ông ngoại là ..."
  3. Quy trình từng bước: "Muốn ..., trước hết phải ..." / "Giờ tới khúc ..."
  4. Câu hỏi bẫy: "Xong rồi ... hả? Không ..."
  5. Con số tiền bạc cụ thể
  6. Cái khó: "Nhưng mà ... đâu có sướng"
  7. Vòng tuần hoàn: "không bỏ thứ gì hết"
  8. Lời dạy của ông ngoại
  9. Câu chốt hài: cháu làm trò, ông hỏi, cháu đáp
Mỗi câu: (phụ đề, văn bản đọc TTS hoặc None = dùng phụ đề).
"""

TITLE = "Ông ngoại tôi có một đám thợ không lương"

SCENES = [
    ("hook", [
        ("Ông ngoại tôi có một đám thợ kỳ cục lắm.", None),
        ("Làm từ sáng tới tối, không lương, không nghỉ, ai lại gần là bị đánh sưng mặt.", None),
        ("Vậy mà mỗi mùa, tụi nó còn nộp cho ông mấy lít vàng.", None),
    ]),
    ("reveal", [
        ("Tôi là Cò, còn đám thợ của ông ngoại là ong mật rừng tràm.", None),
    ]),
    ("gac_keo", [
        ("Muốn ong tới làm, trước hết phải gác kèo.", None),
        ("Kèo là một khúc cây tràm thẳng, gác nghiêng nghiêng giữa khoảng trống trong rừng.", None),
        ("Cao vừa tầm đầu, có bóng mát, có đường cho ong bay ra bay vô.", None),
    ]),
    ("tu_toi", [
        ("Xong rồi đi bắt ong về thả hả? Không có bắt con nào hết.", None),
        ("Ong đi kiếm chỗ ở, thấy kèo vừa ý là tự bu lại làm tổ.", None),
        ("Bông tràm nở trắng rừng, khỏi cần ai cho ăn.", None),
    ]),
    ("lon_to", [
        ("Chừng hai chục ngày, tổ đã nặng trĩu mật.", None),
    ]),
    ("an_ong", [
        ("Giờ tới khúc ăn ong. Ông ngoại đốt bó un, khói bay mù mịt, ong dạt qua một bên.", None),
        ("Ông chỉ cắt cái ngọn chứa mật, còn phần ổ nuôi ong con thì chừa lại.", None),
        ("Có vậy ong mới làm tiếp, một kèo ăn được mấy lần.", None),
    ]),
    ("tien", [
        ("Một tổ lớn cho mấy lít mật, mật ong rừng tràm bán mấy trăm ngàn một lít.", None),
    ]),
    ("kho", [
        ("Nhưng mà làm chủ thợ đâu có sướng.", None),
        ("Mùa khô phải canh cháy rừng, mưa dầm thì ong bỏ đi, vụng tay là bị chích sưng như cái bánh bao.", None),
    ]),
    ("khong_bo", [
        ("Mật thì bán, sáp ong đem nấu, nhộng ong bà ngoại rang lá chanh thơm điếc mũi.", None),
        ("Không bỏ thứ gì hết.", None),
    ]),
    ("loi_ong", [
        ("Ông ngoại nói: mình không có bắt nó, mình chỉ mời nó.", None),
        ("Lấy vừa đủ, chừa đường sống, năm sau nó còn về.", None),
    ]),
    ("punch", [
        ("Tôi nghe xong, đem một cây kèo gác ngay trên bàn học.", None),
        ("Ông ngoại hỏi: mày gác cái gì đó?", None),
        ("Dạ, con gác thử, coi có ai tới làm bài tập giùm con không.", None),
    ]),
]
