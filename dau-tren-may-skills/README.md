# Đầu Trên Mây · Bộ skill làm phim ngắn

Bộ quy trình tiếng Việt để một người viết, dựng hoặc tiếp quản phim dọc 3D có thể đi từ ý tưởng đến bản giao cho page. Có 21 skill cho Codex, [quy ước chung](AGENTS.md), một ví dụ 9 giây và hai công cụ kiểm tra cục bộ. Bộ này không kèm phim, giọng Main, tài khoản, nhạc hay phần mềm render.

## Điều phối và kiểm tra

- [Tổ chức tập](.agents/skills/dtm-episode/SKILL.md) · [Nét mặt](.agents/skills/dtm-reactions/SKILL.md) · [Cảnh hồi hộp](.agents/skills/dtm-suspense/SKILL.md) · [Liên tục](.agents/skills/dtm-continuity/SKILL.md)
- [Mẫu riêng Thị trấn luật lệ](../projects/town-of-rules/README.md) có cấu hình phim ngang. Dùng --height 1080 cùng --width 1920 cho kiểm MP4 ngang. Kiểm bìa dọc hiện vẫn yêu cầu 1080 × 1920.

## Bắt đầu

Mở thư mục `dau-tren-may-skills` làm thư mục làm việc để đọc hướng dẫn. Muốn áp dụng trong dự án phim khác, chép các thư mục skill cần dùng từ [.agents/skills](.agents/skills) vào `.agents/skills/` ở gốc dự án đó. Hợp nhất những quy ước phù hợp từ `AGENTS.md` với hướng dẫn hiện có. Giữ lại quy định riêng của dự án. Mở phiên Codex mới tại dự án và gọi tên skill trong yêu cầu. Nếu không dùng Codex, đọc trực tiếp các liên kết sau.

| Khi cần | Skill | Kết quả cần có |
| --- | --- | --- |
| Viết, sửa hoặc soi logic | [$dtm-story](.agents/skills/dtm-story/SKILL.md) | Luật, động cơ, bằng chứng, lựa chọn và kết quả |
| Kiểm tạo hình, hook và khả năng diễn trước phim | [$dtm-lookdev](.agents/skills/dtm-lookdev/SKILL.md) | Mẫu có tiếng, ảnh nhân vật, bằng chứng đạt/chưa đạt và ghi chú vật liệu/camera |
| Chuẩn bị thu và khớp lời | [$dtm-voice](.agents/skills/dtm-voice/SKILL.md) | Lời cuối, chi phí nếu có, mốc nguồn, thứ tự phát, vai nhép |
| Dựng từng cảnh và tự review | [$dtm-cinematic](.agents/skills/dtm-cinematic/SKILL.md) | Góc máy, diễn xuất, tiếp xúc, khung trước và sau điểm cắt |
| Làm hoặc thay ảnh bìa | [$dtm-cover](.agents/skills/dtm-cover/SKILL.md) | Bìa nguồn, JPG 1080 × 1920, kiểm tra thu nhỏ |
| Render và bàn giao | [$dtm-release](.agents/skills/dtm-release/SKILL.md) | Bản xem hoặc bộ đăng đã kiểm theo yêu cầu |

## Ví dụ yêu cầu

> $dtm-story Viết phim 135 giây về một thị trấn cấm nói thì thầm. Cho nhân vật chính tự chọn phá luật. Cài một âm thanh ở đầu phim để người xem tự hiểu đoạn cuối. Chỉ giao kịch bản.

> $dtm-voice Đối chiếu bản thu đang có với thứ tự câu mới. Liệt kê phần tận dụng được, phần cần thu bù và báo giá trước. Chưa tạo giọng.

> $dtm-cinematic Rà đoạn 00:18 đến 00:27. Mắt nhìn sai hướng và tay chạm cửa quá muộn. Giữ nguyên lời, dựng thử đoạn này rồi kiểm tra hai điểm nối.

> $dtm-cover Đổi tiêu đề bìa, giữ khuôn mặt và bố cục đã duyệt. $dtm-release Cập nhật JPG và ZIP tại máy, xác minh MP4 không đổi. Chưa đăng lên mạng.

## Đi hết một phim

1. Viết [phiếu phân cảnh](.agents/skills/dtm-story/references/phieu.md). Chốt điều khán giả phải hiểu sau mỗi cảnh. Kiểm tra logic trước khi phát sinh chi phí.
2. Chốt lời thực đọc, xác minh quyền và ngân sách. Khi có bản thu, lập mốc nguồn và lịch phát riêng như [demo.json](.agents/skills/dtm-voice/assets/demo.json). Ví dụ thu theo A, C, B nhưng phát A, B, C.
3. Dựng tiếng, khẩu hình và bản thô. Duyệt một cảnh khó trước. Dùng [bảng kiểm cảnh](.agents/skills/dtm-cinematic/references/kiem-canh.md) để tìm lỗi chuyển động mà một ảnh tĩnh có thể bỏ sót.
4. Duyệt liền mạch, làm bìa từ nhận diện đã chốt, dựng bản cuối và kiểm tra. Chọn đúng bản cho người xem hoặc người đăng. Chỉ xuất bản khi được yêu cầu.
5. Ghi lại phiên bản, các mốc đã sửa, lệnh tái dựng, phần còn hạn chế và kết quả kiểm tra để lần sau tiếp tục đúng bản.

## Chạy thử tại máy

Từ thư mục chứa README này, dùng Python 3.10 trở lên. Lệnh đầu dùng thư viện chuẩn và dữ liệu mẫu. Lệnh thứ hai cần FFprobe và FFmpeg trên PATH cùng tệp của bạn. Thay đường dẫn và thông số cho đúng phim.

~~~sh
python -X utf8 .agents/skills/dtm-voice/scripts/check_cues.py .agents/skills/dtm-voice/assets/demo.json
python -X utf8 .agents/skills/dtm-release/scripts/check_release.py phim.mp4 --width 720 --fps 30 --seconds 144 --decode
~~~

Để kiểm cả bộ bàn giao, thêm `--cover bia.jpg --zip laptop.zip`. Mã thoát 0 nghĩa là các kiểm tra được chọn đã đạt. Luôn nghe và xem bản cuối. Hai công cụ chỉ đọc tệp tại máy, không tạo giọng, không render và không đăng.

## Khi có phản hồi mới

Ghi nhận lỗi theo mốc, nguyên nhân và cách kiểm lại. Chỉ đưa vào quy ước chung nếu lỗi có thể lặp ở phim khác. Chẳng hạn “cho thấy lý do đổi việc trước lời mời chia tay” là cách sửa một phim. Quy tắc tái sử dụng là đặt bằng chứng về động cơ trước hành động phụ thuộc vào nó.

## Diễn xuất và âm thanh

| Mức | Skill | Tác vụ |
|---|---|---|
| P0 | [$character-acting](.agents/skills/character-acting/SKILL.md) | Diễn toàn thân cho avatar R6, phối hợp mắt, đầu, vai và tay theo thông tin nhân vật nhận được. |
| P0 | [$action-library](.agents/skills/action-library/SKILL.md) | Chọn, ghép và tái dùng chu kỳ chạy, nhảy, phanh, ngã hoặc cử chỉ cho nhân vật khối trong Blender. |
| P0 | [$comedy-timing](.agents/skills/comedy-timing/SKILL.md) | Dựng hài hình thể có nhịp chờ, phản ứng trễ và cú trả trò đùa trong phim Roblox. |
| P0 | [$living-background](.agents/skills/living-background/SKILL.md) | Thiết kế phố, trường hoặc nhà có hoạt động nền kể chuyện và thay đổi theo thời gian. |
| P0 | [$dialogue-personality](.agents/skills/dialogue-personality/SKILL.md) | Viết thoại Việt có cá tính, phân biệt người kể và thoại tại cảnh, giữ lời hứa và manh mối xuyên tập. |
| P0 | [$sound-design](.agents/skills/sound-design/SKILL.md) | Gắn hiệu ứng và không gian âm thanh vào động tác, đạo cụ, hướng máy và khoảng im lặng. |
| P1 | [$music-direction](.agents/skills/music-direction/SKILL.md) | Thiết kế nhạc nền nguyên bản và chuyển sắc thái giữa hài, căng thẳng và bí ẩn. |
| P1 | [$crowd-behavior](.agents/skills/crowd-behavior/SKILL.md) | Điều phối nhân vật phụ đi bộ, tương tác và phản ứng dây chuyền với sự kiện. |
| P1 | [$prop-interaction](.agents/skills/prop-interaction/SKILL.md) | Dựng hành động đưa, ném, bắt và làm rơi đồ vật có tiếp xúc tay và trọng lượng. |
| P1 | [$animation-qc](.agents/skills/animation-qc/SKILL.md) | Kiểm chuyển động Blender, trượt chân, va chạm, lệch âm hình, giật và bóng mờ trước khi giao. |
| P0 | [$dtm-camera-grammar](.agents/skills/dtm-camera-grammar/SKILL.md) | Chọn góc theo ý nghĩa từng cảnh, kể cả giữ máy tĩnh. |
