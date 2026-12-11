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
- Khó khăn và cách xử lý:
