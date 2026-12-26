# `BìnhDân-Gov` — Hồ sơ Quy hoạch Ý tưởng, Nghiên cứu & Kiến trúc (Idea 5 · Đề 04)

> **Tài liệu nội bộ để rà soát trước khi viết Proposal song ngữ Việt–Anh (Track 1 – The Dreamer, VNPT AI Hackathon 2026).**
> **Cập nhật:** 26/12/2026 · **Đề bài:** `04` — Cơ quan nhà nước (tăng năng suất xử lý hồ sơ, minh bạch, cải thiện sự hài lòng người dân).

---

## 1. Elevator Pitch (Tóm tắt 1 đoạn)

**`BìnhDân-Gov`** là trợ lý giọng nói tiếng Việt 3 miền & ngôn ngữ bình dân đầu tiên tại Việt Nam tập trung trọn vẹn vào **khoảnh khắc bức xúc nhất của người dân: khi hồ sơ bị trả lại hoặc yêu cầu bổ sung**. Thay vì lặp lại các chatbot hỏi đáp thủ tục trước khi nộp (đã có trên VNeID, iHanoi, VNPT SmartBot), `BìnhDân-Gov` giúp **14,2–16,5 triệu người cao tuổi** và nhóm yếu thế thực hiện một vòng khép kín 5 bước: **chụp thông báo trả hồ sơ → cảnh báo giả mạo → "dịch" thuật ngữ hành chính thành 3 việc dễ hiểu & đọc to → nói bằng giọng địa phương để tự soạn đơn giải trình/bổ sung (có xác nhận đọc-lại) → kiểm tra ảnh giấy tờ trước khi nộp lại**, khai thác đồng bộ **5 công nghệ lõi trong hệ sinh thái VNPT AI** (`SmartReader`, `SmartBot`, `SmartVoice`, `VNPT eKYC`, `SmartUX`).

---

## 2. Bản đồ bộ tài liệu trong `temp/plan/`

| Tệp | Vai trò | Khi nào nên đọc |
| :--- | :--- | :--- |
| [00-README-tong-quan.md](file:///home/merlin/project/vnptai/temp/plan/00-README-tong-quan.md) | Trang chủ điều hướng, Elevator Pitch, 5 Core Claims, Map Rubric 100đ & Quyết định cần chốt | Đọc đầu tiên (3 phút) |
| [01-nghien-cuu-va-chong-trung-lap.md](file:///home/merlin/project/vnptai/temp/plan/01-nghien-cuu-va-chong-trung-lap.md) | Kiểm toán 6 hệ thống "Vùng Đỏ" Việt Nam 2024–2026, nghiên cứu 6 mô hình quốc tế (Đức, Ấn Độ, Mỹ, Anh, ACM CHI/FAccT), ma trận khác biệt ≥ 30%, số liệu xác thực & TAM-SAM-SOM | Khi kiểm tra chống trùng lặp & lấy dẫn chứng viết Mục 1.3, 2.2, 3.1, 3.2 |
| [02-claim-y-tuong-va-tinh-nang.md](file:///home/merlin/project/vnptai/temp/plan/02-claim-y-tuong-va-tinh-nang.md) | Giải phẫu 5 Core Claims, trả lời 4 câu hỏi "Bát phở nóng" (BGK UX), 3 Personas, luồng 5 bước (Mermaid), đặc tả 7 nhóm tính năng (`F1`–`F7`) & 3 kịch bản demo | Khi chốt phạm vi sản phẩm & tính năng cốt lõi |
| [03-kien-truc-vnpt-ai-va-mvp.md](file:///home/merlin/project/vnptai/temp/plan/03-kien-truc-vnpt-ai-va-mvp.md) | Chiến lược tối đa hóa 5+2 API VNPT AI, sơ đồ kiến trúc (Mermaid), ma trận tuân thủ mọi giới hạn kỹ thuật BTC, 6 KPI đánh giá AI, kế hoạch MVP 4 ngày (30/12–02/01) & tuân thủ NĐ 13/2023 | Khi rà tính khả thi kỹ thuật, kiến trúc, license OSS & rủi ro |

---

## 3. Tóm tắt 5 Core Claims (Trụ cột lập luận của `BìnhDân-Gov`)

| Mã | Claim (Tuyên bố cốt lõi) | Bằng chứng / Cơ sở chính | Mục Rubric ăn điểm |
| :-: | :--- | :--- | :--- |
| **C1** | **Đúng khoảnh khắc đau nhất (Post-Rejection Gap):** Không làm lại chatbot hỏi đáp trước nộp; đánh thẳng vào vòng *giải mã & khắc phục sau khi bị trả hồ sơ*. | VNeID, SmartBot, Smart Kiosk, iHanoi đều dừng ở tra cứu/nộp mới hoặc đẩy thông báo trạng thái ngắn. Phản ánh DVCQG ghi nhận nhiều bức xúc vì lý do trả hồ sơ chung chung & thiếu chỗ nộp bổ sung. | **1.1, 1.3, 3.1, 3.2** (25đ) |
| **C2** | **Hòa nhập số thực chất cho người cao tuổi & yếu thế:** Chuyển văn bản hành chính → 3 việc đời thường + giọng đọc 3 miền + giao diện nút bấm lớn tự thích ứng. | 14,2–16,5 triệu người ≥60 tuổi (dự báo 18 triệu năm 2030); học từ *India Bhashini / Samadhan Didi* & *CHI 2026* về rào cản thị lực/giọng nói/tâm lý sợ bấm nhầm. | **1.2, 2.1, 2.2, 2.3** (20đ) |
| **C3** | **Đáng tin cậy pháp lý & an toàn trước lừa đảo:** Mọi giải thích đều trích dẫn câu gốc trong thông báo; hạn chót & miễn giấy tờ chạy bằng code tất định; có lá chắn chống thông báo giả & Human-in-the-Loop. | Chuẩn *AWS Automated Reasoning (arXiv:2511.09008)*, *ELGEPA (KI 2025)*, *UK Citizens Advice*; bám **Thông tư 60/2026/TT-BKHCN** & **Nghị định 13/2023/NĐ-CP**. | **4.2, 4.3, 6.2** (25đ) |
| **C4** | **Đầu ra “bát phở nóng ăn ngay”, không phải lời khuyên suông:** Tự soạn sẵn **Gói hồ sơ bổ sung** (`.docx`/`.pdf` chuẩn thể thức NĐ 30/2020) từ lời nói + CCCD eKYC & kiểm tra ảnh giấy tờ trước khi nộp lại. | Tư duy BGK UX Nguyễn Huy Hoàng (*“bán bát phở nóng, đừng bán thịt sống”*) + mô hình *mRelief* (pre-check ảnh giảm trả lần 2) & *KlarText* (soạn văn bản phản hồi chuẩn). | **2.1, 3.2, 5.1, 5.3** (20đ) |
| **C5** | **Khai thác sâu & khớp 100% giới hạn thật của hệ sinh thái VNPT AI:** Phối hợp hữu cơ 5 công nghệ lõi (`SmartReader`, `SmartBot`, `SmartVoice`, `VNPT eKYC`, `SmartUX`), có lộ trình mở rộng sang `vnSocial` & `GenAI ROBOT`. | Tuân thủ 100% xác nhận kỹ thuật BTC trên Telegram (#1039, #1287, #1289) & 7 buổi Training Week (batch STT ≤ 250MB, cache TTS, JSON validate/retry, hash eKYC 5–7 ngày). | **4.1, 4.2, 5.2, 6.1** (30đ) |

---

## 4. Ma trận bao phủ Tiêu chí chấm điểm Vòng 1 (100 điểm · ngưỡng Top 20 ≥ 70đ)

| Nhóm tiêu chí (Trọng số) | Cách `BìnhDân-Gov` ăn điểm tối đa | Tài liệu đối chiếu |
| :--- | :--- | :--- |
| **1. Tính phù hợp (20đ)** | Bám sát Đề 04; Persona 3 tầng (Người cao tuổi / Tổ công nghệ số cộng đồng / Cán bộ Một cửa); số liệu dân số già hóa & phản ánh PAKN DVCQG. | `01` §4, `02` §2–§3 |
| **2. Giá trị đề xuất & Tiềm năng (15đ)** | Tác động nhân văn + giảm tải xếp hàng Một cửa + bảng ước tính TAM–SAM–SOM rõ giả định + chỉ số giảm số lần đi lại/trả hồ sơ lần 2. | `01` §4, `02` §1 |
| **3. Tính đổi mới sáng tạo (15đ)** | Kiểm toán 6 hệ thống VN 2024–2026 + bảng so sánh quốc tế → chứng minh **khác biệt ≥ 60% tổ hợp tính năng cốt lõi** (vượt xa ngưỡng 30%). | `01` §1–§3 |
| **4. Phương pháp AI (25đ — cao nhất)** | Kiến trúc lai *OCR + RAG + FSM + Deterministic Rules-as-Code + Push-to-Talk Voice + Read-Back*; xử lý rõ mọi giới hạn thật của API VNPT AI; 6 KPI đo lường. | `03` §1–§4 |
| **5. Thiết kế & Kiến trúc (15đ)** | Luồng 5 bước, 7 nhóm tính năng (`F1`–`F7`), sơ đồ hệ thống Mermaid, phạm vi MVP 4 ngày cực gọn (demo 2 màn hình). | `02` §4–§5, `03` §2, §5 |
| **6. Khả thi & Quản trị rủi ro (10đ)** | Dữ liệu giả lập/công khai hợp pháp, tuân thủ **Nghị định 13/2023/NĐ-CP** (Privacy Card, xóa hash/ảnh sau phiên), phòng chống ảo giác & lừa đảo giả mạo. | `03` §6 |

---

## 5. Checklist 4 điểm cần bạn rà soát & chốt trước khi viết Proposal song ngữ

Trước khi chuyển sang soạn bản Proposal chính thức (VI + EN) nộp trước **23:59 tối nay (26/12/2026)**, bạn vui lòng xác nhận nhanh 4 điểm sau:

- [ ] **Quyết định 1 — Tên sản phẩm (tránh nhầm với `binhdanhocvuso.gov.vn`):** Giữ tên **`BìnhDân-Gov`** (ghi chú rõ *"lấy cảm hứng từ tinh thần Bình dân học vụ số, là công cụ AI thực chiến cho người cao tuổi & Tổ công nghệ số cộng đồng"*) hay đổi sang tên riêng như **`GầnDân AI`**, **`NgheDân-Gov`**, hoặc **`MộtCửa-DễHiểu`**?
- [ ] **Quyết định 2 — Phạm vi API trong MVP 4 ngày Vòng 2:** Proposal Vòng 1 trình bày đủ **5 công nghệ lõi VNPT AI** (`SmartReader`, `SmartBot`, `SmartVoice`, `VNPT eKYC`, `SmartUX`) + **2 mở rộng** (`vnSocial`, `GenAI ROBOT`). Sang MVP 4 ngày Vòng 2 nên giữ **4 API REST chính** (`SmartReader`, `SmartBot`, `SmartVoice`, `VNPT eKYC`) và để `SmartUX` dạng *toggle giao diện chữ to* (nếu SDK cần thêm thời gian tích hợp)?
- [ ] **Quyết định 3 — 3 Kịch bản demo trong Proposal & MVP:** Bạn có đồng ý dùng 3 kịch bản: *(1) Sổ đỏ/Đất đai lệch tên xã sau sáp nhập*, *(2) Trợ cấp người cao tuổi bị đòi giấy cư trú trái Thông tư 60/2026*, *(3) Thông báo giả mạo đòi chuyển khoản phí xác minh* — hay muốn thay 1 kịch bản sang lĩnh vực khác (ví dụ BHYT/Hộ tịch)?
- [ ] **Quyết định 4 — Ngôn ngữ & định dạng nộp Vòng 1:** Dự định xuất **1 file Proposal song ngữ** hay **2 file tách riêng (`.docx` VI + `.docx` EN)** + kèm slide tóm tắt (`.pptx`)? *(Nhắc: lưu `.docx` chuẩn bằng Microsoft Word để tránh lỗi upload Portal).*
