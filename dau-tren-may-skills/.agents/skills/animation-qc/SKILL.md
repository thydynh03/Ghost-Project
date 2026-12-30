---
name: animation-qc
description: Kiểm chuyển động Blender, trượt chân, va chạm, lệch âm hình, giật và bóng mờ trước khi giao.
---

# Kiểm chuyển động Blender, trượt chân, va chạm, lệch âm hình, giật và bóng mờ trước khi giao

## Chuẩn bị

Xác định bản nguồn, số khung, fps và khổ. So thời lượng âm với số khung chia fps. Quét khoảng chết, khung thiếu và bước nhảy biến đổi trừ điểm cắt đã khai báo.

## Thực hiện

Đo độ trôi của cùng một điểm trên đế theo tọa độ thế giới trong pha trụ. Xem chậm vùng vai, tóc, bàn tay và đạo cụ. Chụp trước và sau tiếp đất. Tốc độ 60 fps không chứng minh chuyển động đúng.

## Ví dụ trong Thị trấn luật lệ

Nếu hai người chạy cùng nhịp, so mốc chạm trái phải và khoảng cách dịch chuyển. Đổi pha, sửa root và căn tiếng bước sau khi sửa chân. Xem lại ở tốc độ thật.

## Kiểm tra và bàn giao

Báo đạt, lỗi hoặc chưa kiểm cho từng mốc, kèm ảnh, cách tái hiện và ưu tiên. Giữ file cũ nếu bản mới chưa được duyệt. Không suy hiệu suất khán giả từ điểm nội bộ.

## Thực hành với rig R6

Chạy python scripts/qc.py take.jsonl. Mỗi dòng có frame nguyên, min_z đế giày, visible_faces số mặt đang bật trên một nhân vật, grip_error khoảng cách tới điểm nắm, planted ánh xạ tên chân sang [x,y,z] thế giới. Bỏ tên chân khi nhấc. Ngưỡng mẫu 0,045 đơn vị cho nhân vật cao khoảng 5. Báo rõ trường bỏ trống vì chương trình chỉ kiểm dữ liệu đã xuất. Xem thêm giao cắt tay, tóc và đạo cụ bằng hình.
