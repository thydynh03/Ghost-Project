# Từ trang kịch bản tới một tập phim

Dùng [mẫu](studio/demo.json) để thử ý tưởng. Mỗi tập chính thức có thư mục private/EPxx với script, shots, takes, mix, frames, review, exports. Mỗi lần giao có mã phiên bản. Khi đổi một cảnh, đánh dấu các tệp phụ thuộc để dựng lại đúng phần.

## 01 · Chốt cốt truyện

Đọc quy ước series và 10 giây cuối tập đã duyệt. Ghi điều khán giả biết, điều Noah biết, điều chưa được tiết lộ. Viết một câu nối luật, lựa chọn, hậu quả, vật chứng. Cho người xem nhận được câu trả lời cho một câu hỏi trước khi đặt câu tiếp theo. So từng câu với lời hứa trong tiêu đề. Không dùng lời giải của tập sau làm tiêu đề.

## 02 · Viết cho tiếng Việt

Noah kể ngôi tôi. Giữ câu thoại trực tiếp ở những lần thay đổi quan hệ. Mẹ nói ngắn khi nguy hiểm, cô bé nói như đang nhắc một chuyện rất thường. Tách câu kể và câu thốt ra. Đọc thử trên đồng hồ. Trong 3 giây đầu thử tắt tiếng xem có câu hỏi chưa, giây 5 đã thấy mâu thuẫn chưa, giây 15 có luật hoặc hậu quả chưa, giây 30 có lựa chọn mới chưa. Đây là mốc rà dựng. Không suy ra retention từ các mốc này.

## 03 · Phân cảnh

Sao chép dòng sau cho từng nhịp trước khi nhập editor.

|ID|Giây vào / ra|Ai biết thêm gì|Mặt trước → sau và lý do|Hành động, chân trụ|Tay và đạo cụ|Góc, tiêu cự, điểm nhìn|Vai nền và độ trễ|Thoại, âm, điểm cắt|
|---|---|---|---|---|---|---|---|---|
|Sổ|19,27 / 27,48|Noah biết mình đã bị ghi nợ|0 → 13 → 4 khi đọc tên|Nghiêng đọc rồi bật lùi|Cô bé giữ gáy sổ, tay kia mở|Trung hai người → cận giấy → mặt|Chủ quầy nhìn sau Noah|Lật giấy, im, “Khoan…”, đóng sổ|

Đánh số đầu đoạn từ 0 cho âm thanh. Blender dùng frame 1 cho t=0. Với tần số F, lấy frame = 1 + round(t × F). Dùng khoảng [đầu, cuối) cho danh sách cắt. Số mẫu PCM mỗi hình ở 48 kHz và 60 fps là 800. Tính lại mốc sau mỗi lần cắt.

## 04 · Khóa tạo hình và đạo cụ

Dựng ba góc trước, nghiêng, sau và một cận khi nhân vật nói. Noah dáng khối R6, tóc A buzz fade hai đường kẻ, áo xanh. Cô bé nhỏ hơn, tóc vàng kem có khối tóc trong lấp khoảng thưa, nơ tím, khăn đỏ, tròng nâu có điểm sáng và mi cong. Kiểm xuyên tóc khi cúi. Gắn mắt và miệng theo bề mặt đầu. Tắt các mesh mắt, miệng cũ khi thay texture. Dùng nét miệng, không để khối lưỡi rời. Giữ màu kẹo, giấy gói và tay cầm giữa các góc.

## 05 · Thu và dựng âm thanh thô

Bảng thu gồm mã câu, vai, mục đích, chữ gửi thu, tệp, đoạn nguồn, thời điểm phát, chế độ kể ngoài hình hay nhép, quyền sử dụng. Kiểm theo demo của dtm-voice. Với ElevenLabs, chọn giọng được phép, kiểm model, ngân sách, báo giá thật. Lưu mã lượt trong private để truy vấn nếu mất kết nối. Không thu lại cả tập khi chỉ thay một câu. Nếu chưa có giọng, dùng SRT canh nhịp và tự thu tại máy. Chừa hơi trước câu đáp. Chỉ đổi miệng của người đang nói trực tiếp.

## 06 · Dựng thử và chỉnh diễn

Làm thử bàn tay, chuyển trọng tâm, mắt và nhịp nghỉ ở tốc độ thật. Mắt tìm mục tiêu → đầu quay → vai đổi hướng → tay tới → cơ thể hồi. Xuất clip câm. Nếu người xem không hiểu vì sao cười, sửa hành động trước tiếng hài. Dùng play và join của action-library, đặt điểm trụ từ đế giày thế giới trước khi bù gốc. Trong pha trụ dùng FootLock riêng từng vai. Tách điểm nắm từ ma trận tay cộng offset. Khi ném, nội suy từ vị trí buông đến vị trí tay ở thời điểm bắt, cộng 4hu(1−u) trên trục Z. Kiểm trước, đúng, sau cả hai tiếp xúc. Ghi JSONL theo animation-qc.

## 07 · Máy, nền và ánh sáng

Chọn cỡ cảnh từ thông tin cần đọc. Giữ hai bàn tay khi đổi chủ. Dùng insert cho sổ, không quay vòng lúc đọc. Đổi trục qua cảnh trung tính. Đặt vùng cấm quanh mặt, bàn tay, chữ. Cho mỗi NPC một đích, độ trễ và đường ra. Quầy, đồng hồ, cửa, đèn phải có trạng thái trước và sau chuông. Môi trường chuyển ấm sang lạnh theo sự kiện. Giữ sáng viền tóc, kiểm da và điểm sáng mắt trước khi tăng độ bóng. Khung dọc và ngang cần thử lens riêng. Chụp keyframe ở chuyển động lớn nhất.

## 08 · Render và thay cảnh

Khóa kích thước, FPS, tỉ lệ pixel, màu và hướng trục. Lưu scene nguồn rồi render PNG có số thứ tự. Kiểm một frame khi mở file mới và khi chạy liên tục, nhất là vật có hide_render. Đặt khóa trạng thái ban đầu. Đo giây mỗi hình và dung lượng trên vài chục ảnh thật trước khi nhân toàn tập. Một hàng đợi Blender cho GPU yếu. Nếu ngắt, kiểm file cuối và tiếp tục từ ảnh lỗi đầu tiên. Không nội suy để che thiếu khung. Thay đúng dải bị hỏng, giữ bản trước khi sửa.

## 09 · Mix và chữ

Tách lời, nhạc, hiệu ứng. Đặt tiếng theo frame vật chạm, tiếng cảnh báo có nguồn trong hình. Hạ nền theo biên độ lời, kiểm mono và loa điện thoại. Đo peak sau nén AAC. Tắt nhạc thử ở cú mất điện. Không lấy nhạc từ Shorts. Dùng stem tự làm hoặc được cấp quyền. Tạo SRT từ mốc phát thật, ASS khi cần tô từ khóa. Giữ tên người nói, giờ và số vật chứng đúng. Nếu burn-in, đừng bật đồng thời SRT. Kiểm chính tả và thời lượng đọc trên màn hình nhỏ.

## 10 · Bàn giao

Dựng master ngang 1920 × 1080, 60 fps, H.264 yuv420p và AAC. Khi ghép copy stream, từng clip phải cùng thông số, time base và cấu hình encoder. Nếu khác hãy chuẩn hóa trước. Kiểm bằng check_release.py với --height 1080 --width 1920 --fps 60 --seconds tính từ số hình --decode. Xem hook, mọi điểm nối, cảnh tối, chữ điện thoại và cảnh sau credit. Ghi các lỗi chưa sửa. Tách master và bản web 1280 × 720, giữ 60 fps, faststart. Chỉ đưa tệp cho phép lên web. Thử truy cập không đăng nhập, tải đủ byte, phát trên điện thoại và sao chép link đúng phiên bản. Giao bản xem và đăng YouTube là hai quyết định riêng.
