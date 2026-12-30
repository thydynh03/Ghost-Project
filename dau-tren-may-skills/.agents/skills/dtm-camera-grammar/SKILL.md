---
name: dtm-camera-grammar
description: Chọn góc máy, cỡ cảnh, chuyển động và điểm cắt cho storyboard hoặc cảnh Roblox 3D. Dùng khi cần truyền thông tin bằng hình, giữ trục và hướng nhìn, hoặc quyết định giữ máy tĩnh. Không tự áp nhiều kỹ thuật vào một cảnh.
---

# Chọn góc theo câu chuyện

## Trước khi đặt camera

Viết một dòng cho mỗi nhịp. Ai đang biết điều gì, khán giả phải thấy gì, điều gì cần giấu, khoảnh khắc nào làm thông tin thay đổi? Nếu không có thay đổi, thử giữ cú máy hiện tại. Chuyển động của diễn viên trong một khung tĩnh có thể đủ.

Bắt đầu với bản đơn giản nhất ở tầm mắt. Chọn khung để thấy người hoặc vật cần đọc. Chỉ đổi góc khi góc cũ che khuất bằng chứng, đánh mất hướng di chuyển, hoặc làm sai điểm nhìn mong muốn. Chỉ cho máy chạy khi có động cơ đi theo, khám phá, tách nhân vật khỏi nhóm hoặc chủ động thay đổi khoảng cách cảm xúc.

Đọc [bảng chọn theo tình huống](references/selection.md) khi có nhiều phương án. Không bốc lần lượt kỹ thuật từ bảng, không đặt chỉ tiêu số cú cắt hay dùng một góc cho mọi hook.

## Chốt vị trí và chuyển động

1. Vẽ trục giữa hai người hoặc theo đường chạy. Đánh dấu vị trí trái phải của từng nhân vật và hướng nhìn ra ngoài khung. Nếu phải vượt trục, cho thấy đường máy đi qua, hoặc tái lập hướng bằng một khung rõ không gian.
2. Tách bốn quyết định. Cỡ cảnh cho thấy bao nhiêu, góc cao thấp đặt ta ở đâu, tiêu cự và khoảng cách ảnh hưởng phối cảnh ra sao, máy có cần di chuyển không. So ở cùng khổ chiếu và cùng vùng an toàn phụ đề. Không chép số mm từ máy quay thật khi chưa biết cảm biến hoặc sensor fit của Blender.
3. Với động tác ném, bắt, nhảy, té, xác định khung lấy đà, đỉnh, tiếp xúc, hồi dáng. Cho thấy nguyên nhân và hậu quả. Nếu cần cắt giữa động tác, kiểm vật thể, chuyển động và hướng ở hai phía điểm cắt. Ưu tiên một cú liên tục khi quỹ đạo là trò vui.
4. Với bí ẩn, xác định khán giả biết trước, cùng lúc hay sau nhân vật. Chọn chủ thể nét và khoảng trống theo thứ tự lộ thông tin. Không tự thêm cảnh quái vật, phản diện hay vật chứng trái canon.
5. Ghi giây hoặc frame vào ra, vị trí máy, điểm ngắm, tiêu cự, động cơ, điểm dừng, điều kiện bỏ cú máy. Đặt key ở hai khung liền nhau hoặc đổi camera tại điểm cắt để tránh quét xuyên cảnh. Giữ thời gian nguyên khung, khóa chuyển động khi chủ ý đứng máy.

## Kiểm tra trước khi render dài

- Xem bản thô không tiếng ở kích thước điện thoại. Nhờ người chưa biết cốt truyện chỉ ra ai làm gì, ai nhìn ai và lúc nào tình huống thay đổi. Nếu chưa thử với người xem, ghi đó là đánh giá nội bộ.
- So một bản tĩnh với bản có thay đổi góc. Giữ phương án dễ hiểu hơn nếu khác biệt cảm xúc chưa thuyết phục. Xem sát điểm cắt, kiểm mắt, tay, vật chứng, bóng và chữ, nhất là cảnh 9:16.
- Xem lại với âm thanh. Tránh để camera báo trước trò đùa hoặc tác nhân kinh dị chỉ vì có tiếng chuyển cảnh. Ghi cả góc bị loại và lý do khi nó ảnh hưởng quyết định dựng.
- Kết hợp dtm-cinematic để dựng, character-acting cho diễn xuất và animation-qc để kiểm tiếp xúc. Không tự thay bản phát hành đã duyệt.

## Thực hành với rig R6

Dùng scripts/camera_presets.py, shot(tên,u) với u trong [0,1], nhận vị trí, điểm nhìn và tiêu cự mm. Cộng gốc diễn viên vào cả hai điểm. Với snorri bám đầu. Dùng orbit(t,face) theo giây 0–3,5 và tâm mắt tính trong hệ gốc nhân vật. Đọc references/motion.md trước khi chọn. Nếu mặt bảng hoặc đường kẹo bị mất, trả về máy tĩnh.
