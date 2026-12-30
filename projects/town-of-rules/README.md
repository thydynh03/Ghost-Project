# Studio · Thị trấn luật lệ

Đây là mẫu mới cho series. Cấu hình, bối cảnh, vai Noah và Red nằm ở đây. Bộ kỹ thuật chung vẫn ở [thư viện](../../dau-tren-may-skills/README.md). Thư mục này không phụ thuộc Codex.

## 1. Chuẩn bị

Cài [Python](https://www.python.org/downloads/) 3.10 trở lên, [Blender](https://www.blender.org/download/lts/4-5/) 4.5 LTS và [FFmpeg](https://ffmpeg.org/download.html) có libx264, AAC, ffprobe. Dùng PATH hoặc khai báo Blender riêng. Ví dụ PowerShell từ gốc repo, thay đường dẫn theo máy.

```powershell
$env:BLENDER = "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
$env:Path = "C:\ffmpeg\bin;" + $env:Path
$env:PYTHONUTF8 = "1"
& $env:BLENDER --version
python --version
ffmpeg -version
ffprobe -version
```

Trên macOS hoặc Linux dùng python3 nếu cần, đặt biến BLENDER trỏ thẳng tới tệp thực thi. Không cần pip cho mẫu. Blender chạy Python riêng. Nếu Workbench lỗi GPU, kiểm driver và thử mở Blender tại máy có ngữ cảnh đồ họa. Không cam kết chạy trên máy chủ thiếu GPU.

## 2. Chọn và dựng

1. Chạy `python projects/town-of-rules/studio/run.py` từ gốc. Mặc định là mẫu 8 giây, 4 cú máy, Workbench 640 × 360, 12 hình/giây. Kiểm tra tệp film.mp4, âm thanh hiệu ứng, film.vi.srt, scene.blend và PNG trong thư mục .work có mã phiên bản mà lệnh in ra. Đặt SRT cùng tên gốc như hướng dẫn của trình phát hoặc nạp trực tiếp.
2. Mở [editor.html](studio/editor.html) từ ổ đĩa, nhân đôi, bỏ hoặc di chuyển thẻ. Mỗi thẻ có thời lượng, vai, động tác, mặt, máy, nền, vai phụ, vật và hiệu ứng. Đọc gợi ý điều kiện đổi mặt. Nút tải tạo shots.json. Lưu vào projects/town-of-rules/studio/. Có thể mở lại JSON bằng ô chọn tệp.
3. Kiểm tra, chạy nháp rồi mới chạy bản lớn. Các lệnh sau dùng cùng kế hoạch.

```sh
python projects/town-of-rules/studio/run.py --list
python projects/town-of-rules/studio/run.py projects/town-of-rules/studio/shots.json --check
python projects/town-of-rules/studio/run.py projects/town-of-rules/studio/shots.json
python projects/town-of-rules/studio/run.py projects/town-of-rules/studio/shots.json --final
```

4. Bản lớn dùng EEVEE 1920 × 1080, 60 fps gốc. Thêm --vertical khi dựng thử dọc, kiểm lại bố cục riêng. Nối --audio projects/town-of-rules/private/master.wav để dùng bản phối đã có quyền, cùng thời lượng, thay toàn bộ FX tự sinh. Mặc định chỉ có tiếng động tổng hợp và SRT rời. Studio không tự tạo giọng, nhạc, nhép môi hay đăng mạng.
5. Dừng bằng Ctrl+C. Chạy lại nguyên lệnh để tìm PNG thiếu đuôi IEND đầu tiên và render tiếp từ đó. Nếu ảnh sai dù đủ đuôi, dùng --out với thư mục mới. Đổi kế hoạch hoặc mã tạo thư mục mới. Thay riêng âm thanh sẽ thay film.mp4 trong thư mục hiện tại, hãy dùng --out khác để giữ hai bản.

## 3. Tùy biến

- [demo.json](studio/demo.json) là định dạng nhập. Chọn 29 động tác và idle, 20 mặt trong [reactions.json](studio/reactions.json), 13 góc gồm cả máy tĩnh. Thời lượng giây được làm tròn theo từng thẻ. Giữ cảnh dài hơn một động tác đơn sẽ giữ tư thế cuối. Chu kỳ bước lặp, nhân vật chạy tại chỗ trừ khi có dịch gốc. Đặt victory_leap cho bullet và panic cho snorri. Cú orbit mặc định nên dài 3,5 giây.
- market là quầy phố, night đổi vật liệu và cửa sổ, room là phòng, studio là sân khấu trống. NPC là một vai nền. Đổi hàm stage, actor, move trong [scene.py](studio/scene.py) để thêm đồ, rig, đường di chuyển. ledger là bản rút gọn của sổ. Cảnh diễn thật cần rig nắp và trang riêng theo sổ tay. Nét mặt mẫu được dựng bằng hình học theo ID. Trạng thái duyệt trong danh mục thuộc mẫu tạo hình gốc.
- [plan.py](studio/plan.py) giữ danh sách cho phép. Đổi danh sách phải thêm xử lý trong scene.py rồi chạy `python projects/town-of-rules/studio/editor.py` để cập nhật trang offline. Gọi editor.py không cần Blender.
- Mỗi thẻ tạo một nhóm vật thể. Dựng riêng từng phân đoạn khi phim dài. Không dùng lại scene.blend đã sửa thủ công làm đầu ra script, hãy Save As sang private.
- Để dựng đúng chất lượng EP01 cần tự chuẩn bị model có tóc, texture mặt, bối cảnh, thoại, nhạc và hoạt họa theo cảnh. Repo chứa mẫu dựng và công thức. Các tài sản riêng, bản thu, mô hình gốc, khóa và video hoàn chỉnh ở ngoài Git.

Tiếp tục bằng [quy trình](workflow.md) và [bài học dựng thật](ep01.md).
