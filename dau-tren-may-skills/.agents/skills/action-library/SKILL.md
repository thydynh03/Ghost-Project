---
name: action-library
description: Chọn, ghép và tái dùng chu kỳ chạy, nhảy, phanh, ngã hoặc cử chỉ cho nhân vật khối trong Blender.
---

# Chọn, ghép và tái dùng chu kỳ chạy, nhảy, phanh, ngã hoặc cử chỉ cho nhân vật khối trong Blender

## Chuẩn bị

Tìm danh mục động tác trong dự án. Kiểm trục tiến, đơn vị, chân trái phải, gốc xoay và tốc độ khung. Chọn động tác theo ý định, không dùng một chu kỳ cho cả nhóm.

## Thực hiện

Với bộ mẫu MotionLab, dùng actions.sample(name, t) tính bằng giây và contacts để đánh dấu tiếp đất dự kiến. Chép vào bản rig thử. Pha chân và dịch chuyển gốc phải khớp khoảng cách di chuyển. Ghép từ tư thế hiện tại sang đầu đoạn bằng trọng số tăng dần.

## Ví dụ trong Thị trấn luật lệ

Noah dùng panic rồi thoát khung. Cô bé xuất phát trễ, dùng skip và brake. Chọn chân trụ khi nối, giữ đường đi liên tục và kiểm lại nhịp sau đổi tốc độ.

## Kiểm tra và bàn giao

Xuất danh mục tên, frame vào ra, tốc độ, sự kiện, đường dẫn nguồn và clip minh họa. Đo trượt bàn chân trong pha trụ trước khi chuyển qua animation-qc.

## Thực hành với rig R6

Chạy python scripts/motion_v2.py để in danh mục. Đặt thư mục scripts vào sys.path rồi gọi motion_v2.play(name, giây). Kết quả là Pose theo độ, hướng tiến −Y, trục đứng Z. Dùng join(pose_cũ, tên, giây, .16) khi nối. Các nhịp mới dài 1 giây. beats[name] là thời điểm nhấn, không phải độ dài. Nếu đổi tốc độ, đổi cả mốc âm thanh và tiếp đất. Khi gắn rig phải bù độ cao theo đế giày và khoá chân trụ riêng. Với victory_leap dùng mốc tiếp đất 0,82 s. Để khóa một chân, tạo plant.FootLock() riêng cho từng vai, gọi step(tên_chân, điểm_đế_thế_giới_chưa_bù) rồi cộng kết quả vào gốc từng frame. Gọi step(None) khi nhấc chân, tạo lại bộ khóa sau mỗi cú cắt. Kiểm tra lại tay cầm đồ sau khi bù gốc.
