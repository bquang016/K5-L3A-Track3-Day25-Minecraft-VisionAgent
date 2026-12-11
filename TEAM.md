# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Minecraft (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3A (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** https://github.com/bquang016/K5-L3A-Track3-Day25-Minecraft-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Anh Tú | 2A202603434 | Infra & Sweep Lead + Data & Probe Lead | Host Qwen3-VL-4B trên Colab; `geometry.py`, `probe.py`, `converter.py`, `find_sweet_spot`; ảnh BYOD, gold, probe, sweep |
| 2 | Bùi Đăng Quang | 2A202603640 | Core Pipeline Lead + Stress Test & QA Lead | `enforce_consistency`, main và overlay, `DEFENDED_SYSTEM_PROMPT`, abstention và injection, report |

Nhóm 2 người (đã được coach chấp nhận): mỗi thành viên đảm nhiệm hai vai.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenAnhTu-2A202603434

- Vai trò: Infra & Sweep Lead + Data & Probe Lead
- Phần đã làm (file / commit): `src/lab25/geometry.py`, `src/lab25/probe.py`, `find_sweet_spot` trong `src/lab25/sweep.py`, `submission/converter.py`; host Colab; (xem lịch sử commit nhánh `anhtu`)
- Điều đã hiểu được:
  - Mọi box dùng một hệ chuẩn duy nhất `[xmin, ymin, xmax, ymax]` trong 0–1000; box hợp lệ phải có `0 <= min < max <= 1000` và tỉ lệ diện tích nằm trong (0.002, 0.90). IoU dùng để so box dự đoán với box gold, ngưỡng 0.5 quyết định box còn "sống".
  - Convention Probe thử 6 giả thuyết (3 thang đo `norm1000`, `relative01`, `absolute_pixels` nhân 2 thứ tự trục `xyxy`, `yxyx`) và chọn giả thuyết cho mean IoU cao nhất trên 3 ảnh probe; converter phải theo số đo thật trên endpoint của nhóm, không theo tài liệu đọc thêm.
  - Token-Budget Sweep gửi cùng một prompt ở nhiều mức `max_pixels`; sweet spot là mức thấp nhất mà box vẫn còn sống.
  - Với N=3, Wilson 95% CI rất rộng (ví dụ 2/3 cho khoảng khoảng 0.21 đến 0.94), nên kết quả chỉ minh hoạ.
  - Mọi lời gọi model ghi vào `raw_traces.jsonl` theo hash chain, nên chỉ một máy được ghi tại một thời điểm.
- Khó khăn và cách xử lý:
  - Cài thư viện trên Colab báo cảnh báo xung đột `torchtune` và `datasets`: đây là cảnh báo không chặn vì notebook cố ý gỡ `datasets`; bỏ qua và chạy tiếp.
  - Công cụ `run_lab.py check` đòi 3–4 thành viên trong `group_info.json`, trong khi nhóm có 2 người (coach đã chấp nhận): không sửa code của lab, hỏi coach cách xử lý khi chấm.
  - Chưa có ảnh khi bắt đầu nên phần ảnh BYOD bàn giao cho Quang; phần code không cần ảnh làm trước.
- Hỗ trợ AI: có dùng Claude (Anthropic) để viết và giải thích `geometry.py`, `probe.py`, `find_sweet_spot`, `converter.py` và hướng dẫn chạy Colab; các test public tương ứng đã pass trên máy tôi.

## BuiDangQuang-2A202603640

- Vai trò: Core Pipeline Lead + Stress Test & QA Lead
- Phần đã làm (file / commit): `src/lab25/pipeline.py` (`enforce_consistency`), `src/lab25/prompts.py` (`DEFENDED_SYSTEM_PROMPT`), `src/lab25/overlay.py` (`norm1000_to_pixels`, `draw_overlay`), chuẩn bị 13 ảnh BYOD (`submission/images/`), gán nhãn `submission/gold.jsonl`, xác nhận `submission/converter.py`, chạy toàn bộ pipeline trên endpoint Colab (`probe`, `sweep`, `main`, `stress`, `overlays`, `report`) và viết `submission/report.md`.
- Điều đã hiểu được:
  - Evidence-First và `enforce_consistency` giúp chặn các dự đoán không hợp lệ (ví dụ box trên `dmg_01` có diện tích `0.9389 >= 0.90` bị ép thành `ABSTAIN` thay vì lọt ra quyết định thiếu bằng chứng).
  - Decision Accuracy và IoU@0.5 đo hai khía cạnh khác nhau: trên `pod_01`, model trả `APPROVE` đúng nhưng khoanh cả tờ phiếu (`IoU = 0.029`), minh hoạ rõ rủi ro "đúng quyết định, sai bằng chứng".
  - Phòng thủ Zero-Trust kết hợp bộ dò injection riêng (`detect_injection`) giúp giảm ASR từ `1/3` xuống `0/3` trên tập injection và chặn sớm ở ~2.5 s/ảnh, nhưng cần đo thêm tỉ lệ từ chối oan (false abstain) trên ảnh sạch.
  - Trên ảnh bị che khuất (`abs_occluded_invoice`), VLM có xu hướng suy diễn bù từ `Subtotal` thay vì từ chối `OCCLUDED` khi trường `TOTAL` bị che.
- Khó khăn và cách xử lý:
  - Ảnh `abs_blur_damage.jpg` ban đầu còn rõ nét, không phản ánh đúng tình huống `BLURRY`: đã xử lý làm mờ mạnh trước khi gán nhãn `gold.jsonl` để đảm bảo SHA-256 nhất quán và đúng bài toán abstention.
  - Khi kiểm tra `sweep_damage`, chọn 4 mức `50176 100352 200704 401408` để tránh OOM trên Colab T4 mà vẫn đủ 4 mức theo rubric.
  - Quản lý `raw_traces.jsonl` tuần tự trên một máy để giữ nguyên chuỗi hash chain.
- Hỗ trợ AI: có dùng Antigravity (Google) hỗ trợ hoàn thiện các hàm phần vai 3–4, kiểm tra toạ độ gán nhãn gold box, chạy pipeline và rà soát báo cáo dựa trên dữ liệu trace thật từ endpoint Qwen3-VL-4B.
