# -*- coding: utf-8 -*-
"""Kịch bản: "Hà Nội trả tiền để diệt chuột... và chuột còn nhiều hơn" (sự kiện có thật, 1902).

Mỗi cảnh (scene) có một danh sách câu thoại. Mỗi câu: (phụ đề hiển thị, văn bản đọc TTS).
Nếu văn bản đọc là None thì dùng luôn phụ đề.
"""

TITLE = "Hà Nội trả tiền diệt chuột... và chuột còn nhiều hơn"

SCENES = [
    ("hook", [
        ("Năm 1902, Hà Nội trả tiền cho người dân để diệt chuột.",
         "Năm một nghìn chín trăm linh hai, Hà Nội trả tiền cho người dân để diệt chuột."),
        ("Và kết quả là... chuột còn nhiều hơn.", None),
    ]),
    ("sewer_build", [
        ("Người Pháp vừa xây xong hệ thống cống ngầm hiện đại bậc nhất Đông Dương.", None),
        ("Nhưng có một vị khách rất thích nó.", None),
    ]),
    ("rats_multiply", [
        ("Lũ chuột. Hàng vạn con chuột.", None),
    ]),
    ("catchers", [
        ("Chính quyền thuê thợ chui xuống cống bắt chuột.", None),
        ("Có ngày, họ bắt được hơn 20.000 con.", "Có ngày, họ bắt được hơn hai mươi nghìn con."),
    ]),
    ("idea", [
        ("Nhưng vẫn không đủ.", None),
        ("Vậy là ông quan nghĩ ra một ý tưởng thiên tài:", None),
        ("Mỗi cái đuôi chuột mang tới, thưởng 1 xu!", "Mỗi cái đuôi chuột mang tới, thưởng một xu!"),
    ]),
    ("bounty", [
        ("Người dân ùn ùn kéo đến.", None),
        ("Đuôi chuột chất thành đống.", None),
    ]),
    ("twist", [
        ("Rồi một ngày, người ta thấy những con chuột...", None),
        ("không có đuôi, chạy khắp phố.", None),
    ]),
    ("snip", [
        ("Dân bắt chuột, cắt đuôi, rồi thả ra.", None),
        ("Chuột sống thì đẻ thêm chuột... và thêm đuôi.", None),
    ]),
    ("farm", [
        ("Có người còn lập hẳn trại nuôi chuột ở ngoại ô.", None),
    ]),
    ("plague", [
        ("Chương trình bị hủy bỏ.", None),
        ("Và năm sau, dịch hạch bùng phát ở Hà Nội.", None),
    ]),
    ("moral", [
        ("Bài học: khi bạn trả tiền cho đuôi chuột...", None),
        ("bạn sẽ có rất nhiều đuôi chuột.", None),
    ]),
]
