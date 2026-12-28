---
name: dtm-voice
description: Chuẩn bị lời thu Main tiếng Việt, kiểm tra lượt và chi phí ElevenLabs, canh bản thu với phụ đề và khẩu hình, chỉnh nhịp, phân vai và phối âm cho phim dọc. Dùng cả khi thu bù hoặc sửa miệng nhép sai.
---

# Từ bản thoại đến khẩu hình

## Trước khi thu

- Lấy đúng kịch bản đã duyệt. Tách lời đọc khỏi tên vai, chỉ đạo máy, chỉ dẫn cảm xúc và âm thanh. Gán mã câu ổn định. Đọc thật cả bản ghép để tìm câu cụt, dấu câu gây nuốt chữ, tên riêng dễ đọc nhầm, số và câu bị lặp. Soát ngữ cảnh nhạy cảm trước khi gửi.
- Tìm bản Main đã có và đối chiếu lời cần dùng. Nếu còn đủ câu, tái sử dụng hoặc cắt lại. Khi cần lượt mới, kiểm tra đúng giọng Main của chủ dự án, model được chọn, văn bản cuối, giá hiển thị và số lượt được duyệt. Số ký tự chỉ là dự tính. Không giả giọng khác là Main.
- Nêu số câu, số ký tự, giá, số lượt và phần nào được tạo. Nếu đã có duyệt phù hợp, thực hiện trong hạn mức đó. Dừng nếu vượt trần hoặc thay phạm vi. Khi mất kết nối sau thao tác, kiểm tra lịch sử, kết quả và biến động credit trước khi bấm lại.
- Lưu bản gốc và ghi chú lượt thu riêng tư. Không đưa mẫu giọng hay tài khoản vào kho chia sẻ. Phương án giọng thay thế cần được người dùng chấp nhận.

## Dựng tiếng trước khi dựng miệng

1. Nghe từng đầu và đuôi câu. Cắt theo âm tiết thật, giữ phụ âm cuối và hơi cần thiết. Ghi khoảng nguồn và khoảng phát riêng. Đảo cảnh bằng mã câu. Nếu lặp ký ức, dùng lại chính đoạn âm thanh ấy.
2. Giữ tốc độ, cao độ và giọng vùng miền của Main cho vai chính và lời kể khi đó là yêu cầu. Đẩy nhịp bằng bỏ im lặng thừa và đổi điểm cắt. Tạo khác biệt vai phụ ở cách ngắt, vị trí âm thanh và sắc giọng vừa phải. Kiểm tra thời lượng sau chỉnh.
3. Từ từng làn giọng sau chỉnh, trước nhạc và hiệu ứng, lấy biên độ và độ sáng âm mỗi khoảng 10 ms. Làm mượt ngắn, cho miệng đóng khi im, phân biệt hé, mở, tròn, bẹt. Nếu có căn âm vị, dùng mốc khép môi của m, b, p. Chỉ nhân vật nói trong hình được nhép. Hạ miệng khi cắt cảnh. Lời kể, suy nghĩ, tin nhắn và tiếng ngoài khung giữ miệng đóng.
4. Căn phụ đề theo câu thực phát. Tách ở cụm nghĩa, thường tối đa hai dòng, rõ dấu, tránh mặt và vùng nút ứng dụng. Khi hai nhân vật giống nhau, dùng nhãn vai đúng thời điểm lộ danh tính.
5. Giảm nhạc dưới lời. Gắn tiếng với tiếp xúc và khoảng cách, cho tiếng xa có không gian. Dùng sự im lặng hoặc âm thanh lặp làm bằng chứng. Nghe bản phối bằng loa nhỏ, rà méo tiếng, nhạc lấn và phụ âm bị mất. Chỉ dùng nguồn nhạc được phép.

## Kiểm tra nhanh

Từ thư mục skill, chạy `python -X utf8 scripts/check_cues.py assets/demo.json`. Đây là bảng **sau khi đã có mốc thu**, không gửi dữ liệu hoặc tạo giọng. Mọi mốc tính bằng giây. `takes` lưu câu nguồn, `play` lưu thứ tự phát. `source` là khoảng trong tệp thu, `at` là khoảng thực phát sau xử lý. `mode` nhận `on`, `off` hoặc `narration`. `mouth` là vai nhép, dùng null ngoài hình. Đổi `lane` khi cố ý cho hai vai nói chồng, nghe lại chỗ đó.

Công cụ kiểm tra cấu trúc, không nghe phát âm hay đọc phụ đề trong video. Sau khi thay câu, tạo lại dữ liệu miệng, bản phối, phụ đề và các đoạn hình bị ảnh hưởng. So sánh đầu, giữa và cuối phim với bản thu.
