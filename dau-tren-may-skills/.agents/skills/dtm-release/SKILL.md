---
name: dtm-release
description: Dựng bản duyệt và bản đăng phim dọc, kiểm tra MP4 với FFmpeg, đối chiếu JPG và ZIP, phát hành trang xem trên điện thoại hoặc bàn giao Drive khi được yêu cầu. Dùng cả lúc cập nhật tệp giữ nguyên link.
---

# Xuất phim và bàn giao

## Chọn đầu ra theo yêu cầu

| Nhu cầu | Bản giao |
| --- | --- |
| Xem thử trên điện thoại | Trang có poster và nút phát, MP4 phát trực tiếp, thêm HLS khi cần. Có thể dùng 720 × 1280, 30 fps. |
| Bên cầm page đăng | Ưu tiên dựng từ cảnh gốc ở 1080 × 1920, 60 fps nếu chuyển động và bộ dựng hỗ trợ. MP4 gốc cho điện thoại, JPG rời và ZIP cho máy tính. |
| Chỉ sửa bìa | Giữ nguyên từng byte video. Dùng JPG đã duyệt để cập nhật ảnh rời, ZIP, poster và cấu hình xuất. |

Đây là cấu hình sản xuất của kênh. Nếu nguồn chỉ có 30 fps, giữ đúng thông số hoặc dựng lại từ cảnh. Nhân đôi khung hình không tăng chi tiết chuyển động. Nêu rõ bản xem thử nếu giao độ phân giải thấp hơn bản đăng.

## Trình tự

1. Xác nhận đúng tên phim và phiên bản. Đọc ghi chú lệnh của phim, tìm bản phối cuối, lịch câu thực phát và điểm chia đoạn. Kiểm tra lời, phụ đề, chữ trên đạo cụ, ngày đăng nếu có “tối nay”, bìa và nội dung đi kèm. Đặt tệp xuất mới ở nơi riêng.
2. Hoàn tất âm thanh và khẩu hình, dựng thử đoạn khó, duyệt từng cảnh. Kết xuất các đoạn cùng kích thước, fps và chuẩn màu. Chờ tất cả xong, kiểm tra khung biên rồi ghép và gắn bản phối chung một lần. Ưu tiên MP4 H.264, yuv420p, AAC và faststart. Giữ file gốc tới khi tệp mới qua kiểm tra.
3. Tạo bảng ảnh có mốc đầu, cuối, chỗ cắt, cao trào và đoạn từng lỗi. Xem chuyển động ở tốc độ thật. Đối chiếu tổng số khung với thời lượng dự kiến, độ dài hai luồng, nghe đầu và đuôi. Dùng công cụ kiểm tra bên dưới cho bản MP4 có tốc độ khung cố định.
4. Khi giao page, đặt MP4 gốc và JPG cạnh ZIP. ZIP chứa chính MP4, JPG và hướng dẫn đăng ngắn. Khuyên tải tệp gốc rồi đăng trực tiếp, tránh chuyển tiếp qua kênh nén video. Chỉ thay ZIP cũ sau khi thử đọc lại và so nội dung.
5. Chỉ xuất bản đúng nơi, đúng quyền được yêu cầu. Thử lại từ ngoài phiên đăng nhập nếu cần link công khai. Báo bản đã kiểm và giới hạn kiểm tra.

## Kiểm tra kỹ thuật

Từ thư mục skill, cần Python 3.10 trở lên và FFprobe trên PATH. Thêm FFmpeg khi dùng --decode. Ví dụ cho phim 124 giây, thay số và đường dẫn theo bản thực tế.

~~~sh
python -X utf8 scripts/check_release.py phim.mp4 --seconds 124 --width 1080 --fps 60 --cover bia.jpg --zip laptop.zip --decode
~~~

Công cụ đọc tại máy, kiểm tra cấu hình MP4 dọc, số khung, thời lượng, hai luồng, bìa nếu có, CRC và nội dung MP4/JPG khi chỉ định ZIP. Nó không đánh giá diễn xuất, độ rõ của giọng, bản quyền, độ mượt thực tế hoặc quyền truy cập mạng.

## Xác minh phát hành

- Trang xem chỉ chứa trình phát, poster và bản phát. Dùng video phát trong trang, có điều khiển và MP4 dự phòng. Nếu có HLS, kiểm tra danh sách đã kết thúc, tổng thời lượng, từng đoạn tồn tại, đầu, giữa và cuối phát được. Thử tua qua điểm ghép. Xem lại sau cập nhật để phát hiện bản cũ trong cache.
- Tách nút xem và nút tải. Link MP4 trực tiếp có thể mở trình phát tùy trình duyệt. Chỉ xác nhận tự tải khi có kiểm chứng.
- Drive dùng một thư mục mỗi phim trong kho đã chọn. Đối chiếu tài khoản, tên và ID trước khi thay tệp. Nếu phải giữ liên kết, cập nhật phiên bản của đúng tệp cũ, kiểm tra ID và quyền sau cập nhật. Không mở rộng quyền cả kho chỉ để chia sẻ một phim.
- Nếu kết nối đứt khi đăng, tra trạng thái và so phiên bản trước khi tạo lại. Với link công khai, kiểm tra nội dung thật và kích thước thay vì chỉ nhìn mã HTTP. Ghi rõ nếu mới kiểm tra trên máy tính.
Với master ngang dùng --width 1920 --height 1080. Bỏ --height sẽ giữ kiểm tra khung dọc. Kiểm bìa ngang riêng vì --cover dành cho bìa dọc.
