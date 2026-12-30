---
name: dtm-cinematic
description: Lên shot list, dựng và sửa hoạt hình 3D nhân vật khối kiểu Roblox cho phim dọc. Dùng khi cần camera điện ảnh, bản đồ có chiều sâu, chuyển động chân thực, biểu cảm đúng cảnh, xử lý xuyên vật thể hoặc hình chồng nhau.
---

# Dựng theo hành động và góc nhìn

Khi tạo hình hoặc khả năng diễn chưa ổn, dùng `dtm-lookdev` để kiểm một mẫu hành động trước. Ảnh concept, clip thử và model/rig thật là các loại bằng chứng khác nhau; không dùng hiệu ứng hoặc render dài để thay bước kiểm nhân vật.

## Từ kịch bản sang cảnh

- Chọn công cụ theo dự án có sẵn. Đọc ghi chú và lệnh dựng của chính bộ phim. Với Panda3D, tách môi trường, nhân vật, biểu cảm, lịch cảnh, camera và lớp chữ. Với Studio, kiểm tra đúng bản đồ và cảnh chạy thực tế. Dùng tài sản nguyên bản hoặc được phép.
- Lập một dòng cho mỗi cú máy gồm giây đầu và cuối, điều khán giả được biết, vị trí nhân vật, hướng mắt, vật cầm, chuyển động máy, điểm cắt và mã câu. Đặt mốc theo âm thanh đã căn. Dựng bản thô trước khi thêm hiệu ứng.
- Chụp mặt chính diện, ba phần tư và toàn thân để giữ nhận diện. Với Trê có thể giữ kẹp cam, tóc nâu và áo xanh. Với Mây có thể giữ tóc đen, nơ hồng và khuyên tai. Đối chiếu đúng phiên bản phim. Kiểm tra tóc có che mắt, vai nhô vào cằm hay nơ xuyên đầu.
- Xây map theo đường đi và nhu cầu kể chuyện. Cho người xem biết cửa ra, vật cản và mục tiêu trong cùng một toàn cảnh trước khi cắt cận. Dùng lớp gần, trung, xa, nguồn sáng có lý do và màu tách chủ thể. Giữ dấu mốc đủ đặc trưng để nhận ra nơi cũ ở góc mới.

## Đặt máy dọc

1. Toàn cảnh định hướng. Trung cảnh cho lựa chọn và đối thoại. Cận vật chứng. Cận phản ứng. Đổi thứ tự nếu cần giấu thông tin. Kiểm tra tay và vật chứng ở khung dọc có phụ đề thật.
2. Dùng máy tiến chậm khi nhân vật nhận ra điều gì, máy bám ngang khi cần thấy tốc độ, máy đứng khi khán giả cần phát hiện chi tiết. Giữ hướng chạy, trục đối thoại và khoảng trống phía nhân vật nhìn. Muốn đảo trục, cho thấy lúc máy đi qua hoặc chèn góc trung tính.
3. Với hồi tưởng đổi góc nhìn, giữ mốc không gian, nhịp tiếng và vết nhận diện. Ví dụ hai lần kể cùng một câu, giữ bồn nước số 07 và hai vết xước, đổi từ góc nhìn ống kính sang góc nhìn người đứng cạnh để lộ ai bị kẹt bên trong.
4. Đừng dùng zoom liên tục để chữa nhịp chậm. Cắt đúng lúc tay chạm, mắt đổi hướng hay tiếng vang lên. Nếu cắt cận làm mất nguyên nhân, trả lại một nhịp toàn cảnh.

## Hoạt hình và trạng thái

- Dựng tư thế chuẩn bị, chuyển trọng tâm, tiếp xúc, phản lực rồi ổn định. Ghim chân trụ khi chịu lực. Đặt bàn tay, chân, đạo cụ theo điểm neo của vật thể tương ứng. Diễn ánh mắt trước chuyển đầu, cho lông mày và miệng đổi theo thông tin nhân vật vừa nhận. Chỉ nhép vai đang nói.
- Mỗi cú máy dùng khoảng thời gian nửa mở [đầu, cuối). Tính trạng thái từ mốc phát tuyệt đối để có thể dựng riêng bất kỳ đoạn nào. Đặt lại hướng, biểu cảm, vật cầm, độ hiện, ánh sáng và lớp chữ trước khi bật cảnh mới. Kiểm soát chồng hình có chủ đích bằng thời gian rõ ràng.
- Khi chia đoạn, dùng chỉ số khung hình nguyên ở cùng fps, giữ chung gốc thời gian cho hiệu ứng và khẩu hình. Đặt hạt giống cố định cho đám đông và hiệu ứng có tính ngẫu nhiên. Tách đường dẫn bản duyệt và bản đăng.

## Duyệt trước render dài

Xem [các ca kiểm tra thực tế](references/kiem-canh.md). Dựng thử đoạn khó nhất ở tốc độ thật. Xem khung ngay trước, đúng và sau mỗi điểm cắt, thêm giữa từng chuyển động nhanh. So sánh dựng riêng một khung với cùng khung khi chạy liên tục. Lưu mốc, lỗi, thay đổi và bằng chứng sau sửa. Duyệt từng cảnh rồi xem liền mạch để phát hiện mất nhịp hoặc thông tin bị lặp.

## Chọn góc máy

Khi chọn hoặc thay góc, dùng [dtm-camera-grammar](../dtm-camera-grammar/SKILL.md) để đối chiếu mục đích, hướng nhìn và phương án giữ máy tĩnh trước khi dựng.
