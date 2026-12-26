# 03 — Kiến trúc Tối đa hóa API VNPT AI, Tuân thủ Giới hạn & Kế hoạch MVP 4 Ngày

> **Mục tiêu tài liệu:** Chứng minh **Tiêu chí 4 (Phương pháp AI — 25đ)**, **Tiêu chí 5 (Kiến trúc & MVP — 15đ)** và **Tiêu chí 6 (Dữ liệu, Rủi ro & Tuân thủ — 10đ)** — đảm bảo **mọi API đều dùng đúng năng lực thật BTC xác nhận**.

---

## 1. Chiến lược Tối đa hóa Hệ sinh thái VNPT AI (2 Tầng · Không nhồi nhét)

> **Nguyên tắc BTC (Telegram #1289):** Thể lệ *không cộng điểm theo số lượng API*, mà chấm **lựa chọn công nghệ có cơ sở, phối hợp hợp lý và đo được hiệu quả**. Vì vậy `BìnhDân-Gov` gắn **mỗi công nghệ VNPT AI vào đúng 1 mắt xích không thể thay thế** trong luồng 5 bước:

### Tầng 1 — 5 Công nghệ Lõi trong Sản phẩm (`Core Architecture`)

| # | Công nghệ VNPT AI | Vai trò cụ thể không thể thiếu | Dùng trong tính năng | MVP 4 ngày Vòng 2? |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **`SmartReader`** *(OCR & bóc tách tài liệu)* | Đọc ảnh chụp/PDF thông báo trả hồ sơ (đa trang, ≤ 5.000 trang/file), trả kèm **vị trí dòng chữ + độ tin cậy (confidence)** để làm trích dẫn gốc & kiểm tra ảnh mờ/mất góc. | `F1`, `F3`, `F6` | **✅ Có (Lõi)** |
| **2** | **`SmartBot`** *(RAG + LLM + Agentic Flowise)* | Kho tri thức pháp lý (TT 60/2026, thể thức NĐ 30/2020, ánh xạ địa giới); giải mã Plain-Language; **FSM hội thoại** qua Flowise/Tool Calling; sinh nội dung Đơn giải trình JSON. | `F1`, `F2`, `F3`, `F4` | **✅ Có (Lõi)** |
| **3** | **`SmartVoice`** *(STT batch + TTS + Tóm tắt)* | **STT batch** tiếng Việt 3 miền (MP3 ≤ 250MB) nhận lời nói từng lượt; **TTS** 3 miền (MOS ~3,8/4) đọc hướng dẫn & Read-Back; **Tóm tắt hội thoại** tạo phiếu bàn giao con cháu/Tổ CN số. | `F1`, `F3`, `F4`, `F5`, `F7` | **✅ Có (Lõi)** |
| **4** | **`VNPT eKYC`** *(OCR CCCD + Liveness 2D)* | Quét CCCD tự động điền họ tên, số CCCD, ngày sinh, địa chỉ (**độ chính xác ~99%**), giúp người cao tuổi **không cần gõ tay** và chống mạo danh bằng `Liveness Face 2D` + `Compare Face` (khi cần ký/xuất hồ sơ). | `F4`, `F7` | **✅ Có (Tùy chọn an toàn)** |
| **5** | **`SmartUX`** *(SDK thích ứng giao diện)* | Cá nhân hóa giao diện web/app theo hành vi người cao tuổi (tự động chuyển cỡ chữ lớn, độ tương phản cao, giảm nút bấm dư thừa). | `F5` | **⚠️ Tích hợp SDK nếu kịp; fallback CSS Senior Mode** |

### Tầng 2 — Lộ trình Mở rộng Quy mô Quốc gia (`Post-MVP Scale`)

| # | Công nghệ VNPT AI | Vai trò khi mở rộng triển khai thực tế sau Hackathon |
| :-: | :--- | :--- |
| **6** | **`vnSocial`** *(Trending + Sentiment Analysis API)* | Gom & phân tích cảm xúc phản ánh về lý do trả hồ sơ theo từng địa phương/thủ tục → báo cáo *“Top 3 điểm nghẽn mẫu biểu/thủ tục gây bức xúc”* cho Sở/UBND cải tiến quy trình. |
| **7** | **`GenAI ROBOT`** *(Orion Star / Agent OS 0.4.7)* & **VNPT Smart Kiosk** | Nhúng luồng `BìnhDân-Gov` vào **Ki-ốt thông minh Một cửa (NĐ 309/2026)** & Robot đón tiếp tại 6 trung tâm HCC — tự động **bàn giao ngữ cảnh** đã giải mã cho cán bộ quầy tiếp nhận. |

### Công nghệ bổ trợ mã nguồn mở (ghi rõ License — đảm bảo SHTT)

| Thư viện / Công cụ | Vai trò | License | Lý do chọn |
| :--- | :--- | :--- | :--- |
| **FastAPI** (Python) | Backend điều phối FSM, Rules Engine, cache TTS, đóng gói file | **MIT** | Nhẹ, nhanh, sạch license thương mại. |
| **Pydantic** | Kiểm tra schema JSON đầu ra từ `SmartBot` & kích hoạt retry | **MIT** | Chặn <5% lỗi format JSON từ LLM. |
| **LangGraph** *(tùy chọn)* | Điều phối máy trạng thái FSM ngoài Flowise nếu cần kiểm soát sâu | **MIT** | Giữ luồng hội thoại tất định cho người cao tuổi. |
| **python-docx** | Sinh file Đơn giải trình `.docx` chuẩn thể thức NĐ 30/2020 | **MIT** | Xuất file Word chuẩn mở bằng MS Word. |
| **pypdf** + **ReportLab** | Gộp & xuất PDF chuẩn, nén tránh timeout DVCQG | **BSD-3** | Tránh `PyMuPDF` (AGPL-3.0) để giữ sạch bản quyền thương mại. |
| **Pillow** | Nén/resize ảnh đúng ngưỡng Full HD cho `eKYC` & kiểm tra độ sáng/mờ cơ bản | **HPND** | Nhẹ, tương thích rộng. |

---

## 2. Sơ đồ Kiến trúc Hệ thống & Luồng Dữ liệu

```mermaid
flowchart LR
    subgraph Client["Giao diện Người dùng (Web / PWA · Kiosk-ready)"]
        UI["Senior Adaptive UI\n(SmartUX SDK / Chữ to, 2 nút lớn)"]
        CAM["Camera / File Picker\n(Chụp Thông báo, CCCD, Giấy tờ)"]
        MIC["Push-to-Talk Recorder\n(Ghi âm MP3 15–30s/lượt)"]
    end

    subgraph Backend["Backend Orchestrator (FastAPI · Stateless PII)"]
        MASK["Privacy Card & PII Masker\n(Tự xóa ảnh/hash sau phiên)"]
        FSM["FSM State Machine\n(5 bước tất định)"]
        RULES["Deterministic Rules Engine\n• Hạn chót (Đỏ/Vàng/Xanh)\n• Luật TT 60/2026 & sáp nhập\n• Regex Anti-Scam"]
        VAL["JSON Validator & Auto-Retry\n(Pydantic · tối đa 2 lần gọi lại)"]
        CACHE["TTS Prompt Cache\n(Lưu sẵn câu thoại cố định)"]
        PACK["Document Packager\n(python-docx / ReportLab NĐ 30/2020)"]
    end

    subgraph VNPT["Hệ sinh thái API VNPT AI (Lõi chủ quyền)"]
        SR["SmartReader API\n(OCR PDF ≤ 5.000 trang,\nvị trí chữ + confidence)"]
        SB["SmartBot API\n(RAG Pháp lý + LLM\n3 mức model / Agentic)"]
        SV["SmartVoice API\n(STT batch ≤ 250MB,\nTTS 3 miền, Tóm tắt)"]
        EK["VNPT eKYC API\n(Add File→hash, OCR CCCD,\nLiveness 2D, Compare Face)"]
    end

    CAM --> MASK
    MIC --> MASK
    UI <--> FSM
    MASK --> SR
    MASK --> EK
    MASK --> SV
    SR --> RULES
    RULES --> SB
    SB --> VAL --> FSM
    SV --> FSM
    FSM --> CACHE --> SV
    FSM --> PACK --> UI
```

---

## 3. Ma trận Tuân thủ 100% Giới hạn Kỹ thuật Thực tế của BTC

> **Đây là "vũ khí bí mật" ăn điểm sâu ở Mục 4.2 (15đ):** Mọi giới hạn kỹ thuật BTC đã xác nhận trên Telegram (#1039, #1287, #1289) và 7 buổi Training Week đều được thiết kế giải pháp vòng (*workaround*) rõ ràng ngay trong kiến trúc.

| API VNPT AI | Giới hạn thực tế đã xác nhận | Cách `BìnhDân-Gov` xử lý an toàn trong thiết kế |
| :--- | :--- | :--- |
| **`SmartVoice STT`** | **Không** WebSocket streaming, **không** diarization, **không** phân tích cảm xúc, **chỉ Tiếng Việt**; file MP3 ≤ 250MB (~2h); mic phải **&lt; 30cm** mới chính xác (~95%). | Thiết kế **Push-to-Talk ghi âm theo lượt** (15–30s MP3/lượt, chỉ 1 người nói, không cần diarization/WebSocket) + nhắc bằng giọng đọc *“Bác đưa điện thoại gần miệng một chút rồi nhấn giữ nút Đỏ để nói”*. |
| **`SmartVoice TTS`** | **Không** TTS streaming; **không** VAD/barge-in; có **daily quota**; **dùng riêng token** với STT (dùng nhầm sẽ lỗi). | **Pre-cache toàn bộ câu thoại cố định** (chào, hướng dẫn chụp ảnh, Privacy Card, cảnh báo lừa đảo mẫu) ở server để giảm 50–70% lượt gọi TTS. Tách cứng biến môi trường `VNPT_TTS_*` vs `VNPT_STT_*`. |
| **`SmartBot` (LLM)** | Chỉ nhận **Text** (không nhận PDF/ảnh); **không JSON Mode gốc** (&gt;95% đúng, &lt;5% lỗi); Thẻ API chỉ hỗ trợ `POST`; context **~65K tokens** (giảm nếu bật 5 lượt lịch sử); không seed/cache; `temperature` ~0.7 cố định ở bản cơ bản. | OCR qua **`SmartReader` trước** rồi mới đưa text sang `SmartBot`. Tắt streaming + ép format bằng prompt ngoặc vuông `[...]` + **Pydantic validator & auto-retry (max 2 lần)**. Phép tính hạn chót & luật miễn nộp chạy bằng **Python tất định**. Dùng bản **Agentic Flowise** khi cần chỉnh `temperature` thấp (~0.1–0.2) & đẩy cặp Q&amp;A chuẩn vào Ngân hàng dữ liệu làm cache. |
| **`VNPT eKYC`** | API nghiệp vụ **không nhận ảnh trực tiếp** (bắt buộc `Add File → hash`, TTL **5–7 ngày**); web nên dùng **Liveness 2D**; dễ nhầm `Compare Face` vs `Compare General`; hộ chiếu nước ngoài chỉ đọc MRZ; `crop_param` dễ cắt lẹm ảnh đã crop; Token mức 2/3 an toàn hơn mức 1. | Xây wrapper `ekyc_client` chuẩn: lấy access token **mức 2/3** (`Authorization` header) → upload ảnh Full HD nhận `hash` → **tái sử dụng `hash` mặt trước** từ OCR sang `Compare Face` → truyền `crop_param=0,0` cho ảnh đã căn khung → hiển thị cảnh báo nếu `hash` hết hạn 5–7 ngày. |
| **`SmartUX`** | **Không có REST API riêng** (chỉ cung cấp tài khoản + SDK tích hợp web/app). | Nhúng SDK ở tầng Client Web/PWA. Trong MVP 4 ngày có sẵn **fallback Senior Adaptive CSS** (nút to ≥ 56px, chữ ≥ 20px, tương phản WCAG AA) để không bị chặn tiến độ. |

---

## 4. Bộ 6 Chỉ số & Phương pháp Đánh giá Chất lượng AI (Map Mục 4.3 — 5đ)

| # | Chỉ số đo lường (KPI) | Phương pháp kiểm thử (Ground Truth) | Mục tiêu chất lượng |
| :-: | :--- | :--- | :--- |
| **1** | **Độ chính xác trích xuất lý do & hạn chót** *(Notice Extraction F1)* | Gắn nhãn thủ công bộ **20 thông báo trả hồ sơ giả lập** (đất đai, hộ tịch, trợ cấp, kèm 5 mẫu giả mạo). | **F1 ≥ 92%**; hạn chót chính xác **100%** sau lớp Rules-as-Code |
| **2** | **Tỷ lệ gắn trích dẫn gốc** *(Citation Grounding Rate)* | Đối chiếu mọi gạch đầu dòng giải thích với `span` văn bản gốc từ `SmartReader`. | **100%** ý hướng dẫn có nút xem câu gốc tương ứng |
| **3** | **Tỷ lệ phát hiện thông báo giả mạo** *(Anti-Scam Recall)* | Kiểm thử trên **5 mẫu giả mạo** (STK cá nhân, link lạ, hối chuyển phí) & 15 mẫu thật. | **Recall = 100%** (không bỏ sót lừa đảo); False Positive ≤ 10% |
| **4** | **Độ hợp lệ JSON đầu ra** *(Structured Validity)* | Chạy 50 lượt gọi `SmartBot` liên tiếp qua pipeline Prompt + Pydantic retry. | **≥ 99,5%** hợp lệ (từ &gt;95% gốc) |
| **5** | **Độ hiểu của người cao tuổi** *(Comprehension & Read-Back Success)* | Cho **10–15 người lớn tuổi / người thân** dùng thử 1 kịch bản, đếm số người nhắc lại đúng *"3 việc cần làm"* & số lượt phải nhấn `NÓI LẠI`. | **≥ 85%** hiểu đúng ngay lần nghe đầu; **100%** thông tin trên đơn đã qua xác nhận Read-Back |
| **6** | **Thời gian phản hồi đầu–cuối** *(Latency)* | Đo từ lúc bấm gửi ảnh/ghi âm đến khi nghe tiếng phản hồi (kể cả TTS cache). | Giải mã thông báo: **≤ 5–8 giây**; lượt voice ngắn: **≤ 3–5 giây** |

---

## 5. Phạm vi & Kế hoạch Triển khai MVP 4 Ngày Vòng 2 (30/12 – 02/01)

### 5.1. Cắt gọt thông minh (Trong MVP vs Để sau Vòng 2)

| ✅ LÀM TRONG 4 NGÀY VÒNG 2 (1 luồng end-to-end cực mượt) | 🚫 ĐỂ SAU VÒNG 2 (Post-MVP Roadmap) |
| :--- | :--- |
| Chụp/upload ảnh & PDF thông báo → `SmartReader` + `F3` Anti-Scam | Phân tích diện rộng đa tỉnh bằng `vnSocial` |
| Giải mã Plain-Language (3 việc + trích dẫn gốc) + Đèn giao thông hạn chót + check **TT 60/2026** (bộ luật mẫu 10–15 TTHC tiêu biểu) | Tích hợp trực tiếp Cổng DVCQG / VNeID / iGate sản xuất |
| Soạn **Đơn giải trình / bổ sung** bằng giọng nói (`SmartVoice STT` batch + `VNPT eKYC` OCR CCCD + FSM 4–5 câu hỏi) | Tích hợp phần cứng `GenAI ROBOT` Orion Star tại sảnh |
| Vòng `Read-Back` (`SmartVoice TTS` 3 miền + 2 nút lớn `ĐÚNG RỒI / NÓI LẠI`) + **Privacy Card** | Hỗ trợ đa ngôn ngữ dân tộc thiểu số / tiếng Anh |
| **Pre-Check 1 loại giấy tờ bổ sung** + xuất `.docx`/`.pdf` chuẩn NĐ 30/2020 + bản tóm tắt 1 trang | Thanh toán lệ phí / chữ ký số SmartCA trực tiếp |

### 5.2. Lịch triển khai 4 ngày & Kịch bản Demo 2 màn hình
- **Ngày 1 (30/12):** Nhận API Key VNPT AI, dựng wrapper chuẩn (`SmartReader`, `SmartBot`, `SmartVoice` tách token TTS/STT, `VNPT eKYC` token mức 2/3), nạp kho tri thức mẫu (TT 60/2026 + bảng sáp nhập + 20 thông báo giả lập).
- **Ngày 2 (31/12):** Code backend FastAPI (FSM 5 bước, Rules Engine hạn chót & Anti-Scam, Pydantic JSON validator/retry, TTS prompt cache, bộ xuất `.docx`/`.pdf` chuẩn NĐ 30/2020).
- **Ngày 3 (01/01):** Dựng giao diện Web/PWA **Senior Mode** (Privacy Card, chữ lớn ≥ 20px, nút bấm ≥ 56px, Push-to-Talk, Read-Back, thanh tiến trình minh bạch). Tích hợp end-to-end 3 kịch bản demo.
- **Ngày 4 (02/01):** Test trên 10–15 người thật + 20 bộ mẫu Ground Truth; ghi số KPI lên dashboard kiểm thử; quay video demo & viết thuyết minh MVP song ngữ VI–EN.
- **Mẹo Demo Chung kết (học từ quán quân 2025 do BGK UX chia sẻ):** Dùng **2 màn hình song song** — *Màn hình 1:* Điện thoại người cao tuổi thao tác chụp giấy & nói → *Màn hình 2:* Màn hình con cháu/cán bộ Một cửa nhận ngay bộ hồ sơ hoàn chỉnh + log kiểm chứng độ tin cậy & trích dẫn gốc.

---

## 6. Tính khả thi Dữ liệu, Quản trị Rủi ro & Tuân thủ Nghị định 13/2023 (Map Mục 6.1 & 6.2 — 10đ)

### 6.1. Nguồn dữ liệu hợp pháp
- **Tuyệt đối không dùng hồ sơ thật của người dân chưa được phép.**
- Bộ dữ liệu kiểm thử gồm: (1) Văn bản pháp luật công khai (NĐ 30/2020, NĐ 13/2023, TT 60/2026, danh mục TTHC công khai trên DVCQG), (2) **20 thông báo trả hồ sơ giả lập** biên soạn dựa trên các mô-típ vướng mắc công khai từ mục Phản ánh kiến nghị DVCQG (gồm cả mẫu giả mạo để test Anti-Scam), (3) CCCD mẫu/giả lập công khai cho kiểm thử eKYC.

### 6.2. Tuân thủ Nghị định 13/2023/NĐ-CP
1. **Đồng ý rõ ràng (Explicit Consent):** Hiển thị **Privacy Card** bằng hình ảnh dễ hiểu + đọc to trước khi mở camera/mic.
2. **Tối thiểu hóa & Tự hủy dữ liệu (Zero-Retention):** Không lưu ảnh CCCD, file ghi âm hoặc nội dung đơn trên server sau khi kết thúc phiên (TTL bộ nhớ tạm ≤ 30 phút); chủ động xóa/làm mới mã hash eKYC (không dựa vào hạn mặc định 5–7 ngày).
3. **Truyền tải an toàn & Minh bạch:** Bắt buộc HTTPS; mọi thông số PII (số CCCD, SĐT) được ẩn cục bộ (`****1234`) trước khi ghi log kỹ thuật.
4. **Giới hạn trách nhiệm AI:** Luôn đóng dấu dòng chữ *“Bản nháp do AI hỗ trợ tổng hợp từ giấy tờ & lời nói của công dân — không thay thế quyết định/tư vấn pháp lý chính thức của cơ quan nhà nước”*.

### 6.3. Sổ đăng ký Rủi ro chính & Biện pháp giảm thiểu

| Rủi ro | Mức độ | Biện pháp phòng ngừa & xử lý dự phòng |
| :--- | :-: | :--- |
| **Hallucination pháp lý** (AI giải thích sai điều khoản) | 🔴 Cao | Grounded RAG trên kho luật chính thức + **bắt buộc đính kèm trích dẫn câu gốc** + chạy ngày hạn chót/TT 60 bằng code tất định + cảnh báo Human-in-the-Loop. |
| **ASR nghe sai giọng cao tuổi / phương ngữ nặng** | 🔴 Cao | Push-to-Talk ngắn từng câu + **vòng Read-Back đọc lại từng trường** + 2 nút lớn `ĐÚNG RỒI / NÓI LẠI` (nếu sai 2 lần → gợi ý nhờ con cháu/Tổ CN số sửa tay). |
| **Người dân tin nhầm thông báo giả mạo** | 🔴 Cao | **F3 Anti-Scam Shield** chạy trước bước giải mã; quét đa lớp (regex STK cá nhân + domain + LLM ngữ cảnh); ưu tiên *Recall cao* (thà cảnh báo kiểm tra thêm còn hơn bỏ sót). |
| **Hết daily quota TTS lúc demo / dùng nhầm token** | 🟡 Vừa | **Pre-cache 100% câu thoại cố định**; tách biến `VNPT_TTS_*` vs `VNPT_STT_*`; hiển thị sẵn văn bản chữ lớn làm phương án fallback nếu API voice gián đoạn. |
| **Lỗi JSON sai định dạng (<5%) từ `SmartBot`** | 🟡 Vừa | Tắt streaming, prompt chặt + **Pydantic validator + auto-retry tối đa 2 lần**; nếu vẫn lỗi → trả thông báo thân thiện bằng tiếng Việt (không hiện mã `500/502`). |
