---
name: dtm-lookdev
description: Làm mẫu kiểm tạo hình nhân vật Roblox, hook, diễn xuất, vật liệu và camera trước sản xuất phim đầy đủ. Dùng khi thiết lập phong cách series, đổi rig hoặc xử lý phản hồi nhân vật xấu, đơ, sai chất Roblox. Không thay quy trình kịch bản, thu giọng hoặc bàn giao.
---

# Mẫu hình ảnh và diễn xuất trước phim

## Chọn phạm vi từ yêu cầu

Đọc quy ước dự án, mẫu người dùng chọn, tài sản và bản thu đã có. Ghi nhận kiểu nhân vật, chất liệu, khung hình và giới hạn công cụ. Nếu người dùng chọn dựng cục bộ, giữ workflow đó; một yêu cầu tăng chất lượng không tự cho phép chuyển sang dịch vụ video AI.

Phân biệt ảnh concept, model/rig thật, ảnh render, clip thử và phim hoàn chỉnh. Ảnh concept đẹp không chứng minh rig dựng được động tác tương ứng. Skill là hướng dẫn, không phải renderer hoặc asset có sẵn.

## Quan sát mẫu có bằng chứng

Ghi URL, tác giả, thời điểm xem, đoạn đã xem, điều quan sát trực tiếp và giới hạn. Với mẫu phổ biến, tách số xem công khai/được lập chỉ mục khỏi dữ liệu bên thứ ba. Không suy ra retention hoặc nguyên nhân viral từ tổng view. Với mẫu Roblox, tách nhận diện avatar khỏi ánh sáng/chất liệu: không đổi nhân vật sang người hoạt hình bo tròn chỉ để bắt chước độ bóng của mẫu.

## Khóa tạo hình đủ để thử

- Kiểm rig và asset đang có trước khi tự dựng mới. Nếu dùng tài sản ngoài, lưu nguồn, giấy phép và chỉnh sửa; không trộn phong cách chỉ vì cùng định dạng GLB.
- Giữ silhouette, tỷ lệ, tóc và nét mặt phù hợp phong cách đã chọn. Với Roblox, giữ nhận diện đầu, thân, chi và bàn tay của avatar. Đừng biến tóc thành thanh ngang có thêm vài lọn trang trí.
- Phân biệt vai bằng dáng, tỷ lệ, tóc, trang phục và cách diễn, thay vì chỉ đổi màu áo.
- Render front, 3/4 và toàn thân dưới ánh sáng đủ trung tính để nhìn cấu trúc. Đối chiếu với cảnh phim có ánh sáng thật.

## Dựng một hành động đọc được

Chọn tình huống có ý định và phản ứng, chẳng hạn nhân vật muốn nhìn ra cửa sổ và người khác giữ lại. Thiết kế chuẩn bị → hành động → tiếp xúc → phản lực → ổn định. Cho mắt, đầu và thân chuyển chú ý có thứ tự; không dùng idle lặp để thay diễn xuất.

Mốc thoại lấy từ bản thu thật; khoảng hành động và im lặng được tác giả đặt có chủ ý và ghi riêng. Chỉ vai đang nói trong hình nhép miệng. Khẩu hình theo âm lượng là bản xấp xỉ, không gọi là căn âm vị đầy đủ. Mặt phải diễn cả khi không nói.

Điểm tay trùng tọa độ chưa đủ chứng minh tiếp xúc đẹp: kiểm hướng bàn tay, mặt chạm, độ co khuỷu và phản ứng cơ thể. Dùng góc phụ để tìm xuyên hoặc trượt.

## Camera, vật liệu và hiệu ứng

Mỗi góc máy phải làm rõ mục tiêu nhìn, hành động, vật chứng hoặc phản ứng. Kiểm địa lý trước khi cắt cận, trục nhìn và headroom trong đúng khung xuất. Không dùng chuyển động máy liên tục để che pose yếu.

Tách độ bóng theo vật liệu: tóc/phụ kiện có thể có highlight rõ; da vừa phải; vải ít bóng; kính/kim loại có đặc tính riêng. Kiểm màu vật liệu, color space và exposure trước khi tăng đèn. Không làm toàn bộ nhân vật trông ướt hoặc dùng bloom để che silhouette.

Effect cần có nguồn, diễn biến và phản ứng: mất điện phải tác động nguồn sáng và bóng; lỗi trời cần vị trí trong không gian và hướng nhìn tương ứng. Chuyển động phụ của tóc, khăn, rèm đi sau chuyển động chính, không lắc độc lập vô cớ.

## Giao mẫu và ghi nhận

Dùng [bảng kiểm mẫu](references/kiem-mau.md). Giao clip có tiếng khi cần đánh giá hook/diễn, ảnh nhân vật, bảng ảnh theo mốc, nguồn dựng và ghi chú giới hạn. Độ dài tùy tình huống; mẫu 10–15 giây thường đủ kiểm một chuỗi ngắn, không phải ràng buộc cho mọi phim.

Đánh giá ở tốc độ thật, kiểm frame trước/đúng/sau điểm chạm và cắt cảnh. Xem không tiếng để kiểm ý định, chỉ nghe để kiểm lời, rồi xem cả hai. Khi môi trường không hỗ trợ nghe, ghi giới hạn đó và thực hiện kiểm decode/thời lượng/mức âm; không nói đã nghe kiểm.

Ghi riêng: đã render, đã kiểm kỹ thuật, đã xem chuyển động, phản hồi người dùng, phần đạt/chưa đạt. Không tự chuyển một mẫu thử chưa được chấp nhận thành chuẩn phong cách. Sau khi sửa mẫu, nối sang `dtm-cinematic` để dựng shot và `dtm-release` để kiểm file.
