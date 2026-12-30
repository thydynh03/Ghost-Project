---
name: prop-interaction
description: Dựng hành động đưa, ném, bắt và làm rơi đồ vật có tiếp xúc tay và trọng lượng.
---

# Dựng hành động đưa, ném, bắt và làm rơi đồ vật có tiếp xúc tay và trọng lượng

## Chuẩn bị

Xác định điểm nắm trên từng tay bằng tọa độ thế giới. Theo dõi chủ sở hữu trước, trong và sau hành động. Chỉ một bản đạo cụ được thấy tại điểm chuyển.

## Thực hiện

Chốt tọa độ thả và bắt từ tư thế thật, giải quỹ đạo theo thời gian bay. Khi đổi cha giữ nguyên biến đổi thế giới. Cho tay đón trước khi vật tới và rút lại khi nhận lực.

## Ví dụ trong Thị trấn luật lệ

Kiểm viên kẹo ở khung trước thả, đỉnh cung, trước bắt, lúc chạm và sau bắt. Nếu nắm tay bị che, sửa góc hoặc tay trước khi thêm tiếng.

## Kiểm tra và bàn giao

Giao năm ảnh, thời điểm và khoảng cách vật tới điểm nắm ở hai đầu. Kiểm xuyên mặt, đổi kích thước, nhảy vị trí và tiếng chạm lệch.

## Thực hành với rig R6

Lập bảng vật đang thuộc ai theo frame. Tách tọa độ tay thế giới ở lúc buông và lúc bắt. Với u từ 0 đến 1, nội suy hai điểm và cộng 4hu(1−u) vào Z. Sau khi bắt, dùng lại offset tương đối của tay. Đo sai số giữa tâm vật và điểm nắm đã cộng offset ở cả hai đầu. Xuất grip_error cho animation-qc.
