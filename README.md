# Ghost Project · Thị trấn luật lệ

Bắt đầu bằng [mẫu riêng của series](projects/town-of-rules/README.md). EP01 **Đừng nhìn lên**, bản V5, đã được duyệt. Mẫu chạy độc lập dựng lại tình huống trả kẹo bằng hình khối và vật liệu tạo từ mã. Không cần tài khoản, dịch vụ tạo video hay tệp từ máy tác giả.

| Mục | Tìm ở đâu |
|---|---|
| Chạy thử, chọn động tác, mặt, máy, vai phụ và bối cảnh | [Studio](projects/town-of-rules/README.md) |
| Quy trình một tập từ ý tưởng đến bàn giao | [Sổ tay sản xuất](projects/town-of-rules/workflow.md) |
| Mốc dựng, quyết định và bài học EP01 | [V5](projects/town-of-rules/ep01.md) |
| Skill riêng của phim | [town-episode](projects/town-of-rules/.agents/skills/town-episode/SKILL.md) |
| 21 skill dùng chung, gồm bộ gốc và phần mở rộng | [dau-tren-may-skills](dau-tren-may-skills/README.md) |

```sh
git clone https://github.com/thydynh03/Ghost-Project.git
cd Ghost-Project
python projects/town-of-rules/studio/run.py --check
python projects/town-of-rules/studio/run.py
```

Lệnh cuối cần Blender 4.5, Python 3.10+ và FFmpeg kèm ffprobe. Mở `projects/town-of-rules/studio/editor.html` trực tiếp bằng trình duyệt sau khi clone. Xem hướng dẫn cài và cách dùng bản phối riêng trong Studio.

Khi làm phim khác, sao chép các thư mục con của `dau-tren-may-skills/.agents/skills` vào `.agents/skills` của phim đó. Giữ cả scripts và references. Chỉ lấy quy ước, diễn viên, kiểu khung và thoại của chính phim mới. Mẫu Thị trấn luật lệ dùng đường dẫn tương đối sang thư viện, vì vậy cần clone cả repo để chạy nguyên trạng.
