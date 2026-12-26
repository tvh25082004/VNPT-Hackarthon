# 02 — Làm rõ Claims, Ý tưởng, Personas, Luồng 5 Bước & Đặc tả Tính năng (`BìnhDân-Gov`)

> **Mục tiêu tài liệu:** Làm sắc nét **Claim**, chứng minh tư duy **“bát phở nóng, không bán thịt sống”** (BGK UX Nguyễn Huy Hoàng) và đặc tả đầy đủ 7 nhóm tính năng + 3 kịch bản demo cho Proposal Vòng 1 & MVP Vòng 2.

---

## 1. Năm Core Claims & Cơ chế chứng minh (Claim → Proof)

> Mỗi Claim trong Proposal cần trả lời dứt khoát 2 câu hỏi của Giám khảo: **“Nói điều này có căn cứ không?”** và **“Làm bằng cách nào mà không bị ảo giác AI?”**

| Mã | Claim (Phát biểu rõ ràng, đo được) | Vì sao quan trọng với BGK? | Cách `BìnhDân-Gov` chứng minh / thực thi |
| :-: | :--- | :--- | :--- |
| **C1** | **Tấn công đúng “điểm đau sau nộp” chưa ai giải tại Việt Nam:** Thay vì làm thêm 1 chatbot tra cứu TTHC trước nộp, chúng tôi giải quyết *vòng lặp sửa lỗi sau khi bị trả / yêu cầu bổ sung hồ sơ*. | Tránh hoàn toàn “Vùng Đỏ” của VNeID/SmartBot/iHanoi; tăng mạnh điểm Đổi mới sáng tạo (15đ). | Toàn bộ luồng bắt đầu từ **Tờ thông báo trả hồ sơ / yêu cầu bổ sung** (ảnh chụp hoặc PDF tải từ DVCQG), không phải ô chat hỏi câu chung chung. |
| **C2** | **Xóa rào cản kỹ năng số & thị lực bằng trải nghiệm Voice-First bình dân:** Biến 1 tờ thông báo đầy thuật ngữ thành **3 việc cần làm siêu ngắn** đọc to bằng giọng Việt 3 miền chậm rãi + nút bấm lớn tự thích ứng. | Ăn trọn điểm Tác động xã hội (15đ) & Đối tượng mục tiêu (5đ) gắn với 14,2–16,5 triệu người ≥60 tuổi. | `SmartReader` → `SmartBot` (Plain Language) → `SmartVoice TTS` (Bắc/Trung/Nam, tốc độ vừa) + `SmartUX` (chế độ chữ lớn, tương phản cao). |
| **C3** | **Không ảo giác pháp lý & có lá chắn bảo vệ người yếu thế:** 100% ý giải thích gắn trích dẫn câu gốc trong thông báo; hạn chót & quyền miễn giấy tờ chạy bằng **code tất định**; cảnh báo thông báo giả mạo trước khi hướng dẫn nộp. | Khắc phục nỗi lo lớn nhất của GovTech (AI bịa luật / xúi sai); ăn trọn điểm Phương pháp AI (25đ) & Rủi ro (10đ). | Grounded Citation Span + Python Rules Engine (tính deadline, kiểm tra TT 60/2026) + Anti-Scam Classifier + nhãn *“AI hỗ trợ, không thay thế quyết định cơ quan nhà nước”*. |
| **C4** | **Đầu ra “bát phở nóng ăn ngay” để giảm trả hồ sơ lần 2:** Không dừng ở lời khuyên chung, tự động sinh **Gói hồ sơ bổ sung hoàn chỉnh** (`.docx`/`.pdf` chuẩn NĐ 30/2020) từ lời nói + CCCD eKYC, đồng thời kiểm định ảnh giấy tờ bổ sung trước khi tải lại. | Khớp trực tiếp triết lý BGK UX Nguyễn Huy Hoàng (*đầu ra dùng ngay*) & mô hình *mRelief* đã chứng minh giảm lỗi từ chối. | `SmartVoice STT` (Push-to-Talk) + `VNPT eKYC` (tự điền nhân thân) + `Read-Back` xác nhận + `SmartReader Pre-Check` (mờ/mất góc/đủ loại) + nén PDF tự động. |
| **C5** | **Tối đa hóa hợp lý hệ sinh thái VNPT AI (không nhồi nhét):** Kết nối hữu cơ **5 công nghệ lõi VNPT AI** (đúng giới hạn thật BTC xác nhận) thành 1 sản phẩm có thể chạy trên điện thoại cá nhân, Tổ công nghệ số cộng đồng và Ki-ốt Một cửa VNPT. | Đúng tiêu chí 4 (25đ): *chọn công nghệ có cơ sở, phối hợp hợp lý, đo lường được hiệu quả*. | Kiến trúc mô-đun rõ vai trò từng API (xem [03-kien-truc-vnpt-ai-va-mvp.md](file:///home/merlin/project/vnptai/temp/plan/03-kien-truc-vnpt-ai-va-mvp.md)), sẵn sàng tích hợp thêm `vnSocial` & `GenAI ROBOT` sau MVP. |

---

## 2. Trả lời 4 câu hỏi “Bát phở nóng” (theo BGK UX Nguyễn Huy Hoàng)

| Câu hỏi bắt buộc trên Proposal | Câu trả lời sắc gọn của `BìnhDân-Gov` |
| :--- | :--- |
| **1. Khách hàng mục tiêu là ai?** | **Người cao tuổi (60–75 tuổi), nông dân, người giọng địa phương, ít kỹ năng số** đang gặp vướng mắc với hồ sơ DVC — cùng **Tổ công nghệ số cộng đồng / người thân** hỗ trợ họ. |
| **2. Nỗi đau thực tế đang bỏ ngỏ là gì?** | Nhận thông báo trả hồ sơ đầy thuật ngữ mơ hồ (*“chưa đủ thành phần theo khoản…”, “lệch dữ liệu địa giới”*) → **không hiểu phải sửa gì, sợ bấm nhầm, sợ lừa đảo, dễ bị trả lại lần 2–3**, buộc phải đi xa xếp hàng tại Một cửa. |
| **3. Họ đang gặp khó khăn ra sao?** | Mắt mờ khó đọc chữ nhỏ trên PDF; tay run khó gõ bàn phím dài; các chatbot hiện tại đòi hỏi gõ câu hỏi đúng từ khóa & trả lại đoạn luật dài dòng; không biết giấy nào **được miễn nộp theo TT 60/2026**. |
| **4. “Bát phở nóng ăn ngay” ta trao cho họ là gì?** | Chỉ cần **chụp tờ thông báo → nghe 3 việc cần làm → nói lý do để máy tự viết đơn giải trình → chụp ảnh giấy bổ sung được máy duyệt độ rõ** → cầm ngay **1 bộ file PDF/DOCX hoàn chỉnh** để nộp lại hoặc gửi 1 chạm cho con cháu/Tổ công nghệ số nộp giúp. |

---

## 3. Ba Personas cụ thể

1. **Bác Hùng (68 tuổi, ngoại thành / tỉnh, giọng địa phương) — Người dùng chính:**
   - Có điện thoại Android cũ, dùng Zalo/nghe gọi là chính, mắt kém khi đọc văn bản hành chính trên màn hình.
   - Bị trả hồ sơ sang tên đất hoặc trợ cấp người cao tuổi, đọc thông báo thấy hoang mang, ngại hỏi cán bộ nhiều lần vì sợ làm phiền.
   - *Cần nhất:* Chữ to, ít nút, **nói được – nghe lại được**, chắc chắn không bị lừa tiền và không phải gõ lại thông tin CCCD.
2. **Chị Lan (27 tuổi, Tổ công nghệ số cộng đồng / con gái sống xa nhà) — Người đồng hành:**
   - Thường xuyên phải đọc giúp 10–15 bộ hồ sơ mỗi ngày tại xã hoặc hỗ trợ bố mẹ từ xa qua điện thoại.
   - *Cần nhất:* Nhận được **bản tóm tắt 1 trang ngắn gọn** (trích từ `SmartVoice Summary` + `SmartBot`) kèm **gói file đã nén sạch lỗi** để kiểm duyệt nhanh và nộp giúp trong 2 phút.
3. **Anh Minh (Cán bộ Bộ phận Một cửa cấp xã/phường) — Đơn vị hưởng lợi gián tiếp:**
   - Quá tải sau sáp nhập vì phải giải thích lặp lại lý do trả hồ sơ và xử lý hồ sơ bổ sung sai định dạng/thiếu trang.
   - *Cần nhất:* Người dân quay lại với hồ sơ **đúng loại, rõ nét, có đơn giải trình đúng thể thức** — giảm trực tiếp thời gian tiếp nhận lặp lại.

---

## 4. Luồng trải nghiệm End-to-End 5 Bước

```mermaid
flowchart TD
    S1["Bước 1: Chụp/Tải Thông báo trả hồ sơ\n(Ảnh điện thoại hoặc PDF từ DVCQG)"]
    A1["SmartReader OCR\n(Đọc chữ + vị trí dòng + độ tin cậy)"]
    SCAM{"Bước 1b: Anti-Scam Shield\nPhát hiện dấu hiệu giả mạo?"}
    WARN["BẬT CẢNH BÁO ĐỎ\nĐọc to cảnh báo bằng SmartVoice TTS\n(Dừng hướng dẫn chuyển khoản/link lạ)"]
    S2["Bước 2: Giải mã Bình dân + Đèn giao thông\n• 3 việc cần làm (gắn trích dẫn câu gốc)\n• Tính hạn chót bằng Rules-as-Code\n• Check miễn nộp theo TT 60/2026"]
    TTS2["SmartVoice TTS (3 miền)\nĐọc chậm rãi từng bước"]
    S3["Bước 3: Soạn Đơn bằng Giọng nói (FSM)\n• Quét CCCD bằng VNPT eKYC (tự điền nhân thân)\n• Push-to-Talk batch (SmartVoice STT ≤ 250MB)\n• Hỏi từng câu ngắn gọn"]
    S4["Bước 4: Read-Back & Pre-Check Ảnh\n• Đọc lại thông tin đã nghe (2 nút: ĐÚNG / NÓI LẠI)\n• Chụp ảnh giấy tờ bổ sung → SmartReader check mờ/mất góc"]
    S5["Bước 5: Xuất Gói Hồ sơ Bổ sung\n• Đơn giải trình .docx/.pdf chuẩn NĐ 30/2020\n• PDF giấy tờ đã nén gọn (tránh timeout DVCQG)\n• Bản tóm tắt gửi con cháu / Tổ công nghệ số"]

    S1 --> A1 --> SCAM
    SCAM -->|Có dấu hiệu lừa đảo| WARN
    SCAM -->|Hợp lệ / Nghi vấn nhẹ| S2
    S2 --> TTS2 --> S3 --> S4 --> S5
```

> **Điểm nhấn UX then chốt (theo BGK Nguyễn Huy Hoàng):**
> - Mọi bước xử lý đều hiện **thanh tiến trình bình dân** (*“Cháu đang đọc tờ giấy… → Đang kiểm tra hạn nộp…”*) — tuyệt đối **không** để màn hình chat trống hay lỗi đỏ kỹ thuật kiểu `502`.
> - **Con người luôn giữ quyền cuối cùng:** AI không bao giờ tự gửi hồ sơ; luôn có bước **Đọc-lại xác nhận** và nhãn *“Bản nháp do AI hỗ trợ — vui lòng kiểm tra lại trước khi ký nộp”*.

---

## 5. Đặc tả Chi tiết 7 Nhóm Tính năng (`F1` – `F7`)

| Mã | Tên tính năng | Mô tả cụ thể (Input → Xử lý → Output) | Vai trò chiến lược | API / Kỹ thuật dùng |
| :-: | :--- | :--- | :--- | :--- |
| **F1** | **Bộ Giải mã Thông báo & Đèn giao thông Hạn chót** *(Notice Decoder)* | **In:** Ảnh/PDF thông báo trả hồ sơ → **Xử lý:** OCR trích câu gốc + `SmartBot` dịch sang ngôn ngữ đời thường + code Python tính ngày còn lại → **Out:** Thẻ **3 việc cần làm** + nút *"Xem câu gốc trong giấy"* + nhãn **Đỏ** (≤3 ngày / khẩn) · **Vàng** (4–7 ngày) · **Xanh** (&gt;7 ngày). | **Lõi (Core)** — Không trùng bất kỳ app VN nào | `SmartReader`, `SmartBot`, Python Rules |
| **F2** | **Kiểm tra Quyền Miễn Giấy tờ TT 60/2026 & Địa giới Sáp nhập** | **In:** Danh mục giấy bị yêu cầu bổ sung & địa chỉ cũ/mới → **Xử lý:** Đối chiếu bảng luật tái sử dụng dữ liệu (**TT 60/2026/TT-BKHCN**) & bảng ánh xạ xã/phường sau sáp nhập → **Out:** Gắn cờ *"Bác CÓ THỂ được miễn nộp giấy này nhờ dữ liệu VNeID"* + gợi ý đoạn giải trình trích đúng quy định. | **Khác biệt VN 2027** — Ăn điểm pháp lý & Đề 04 | `SmartBot` (RAG), Bảng Rules JSON tất định |
| **F3** | **Lá chắn Chống Thông báo Giả mạo** *(Anti-Scam Shield)* | **In:** Text OCR từ thông báo → **Xử lý:** Quét kết hợp regex + LLM phát hiện dấu hiệu lừa đảo (số tài khoản cá nhân, hối chuyển "phí xác minh", link lạ không phải `.gov.vn`, thiếu quốc hiệu/số hiệu hợp lệ) → **Out:** Màn hình cảnh báo đỏ + giọng đọc cảnh báo chậm + số hotline chính thức để kiểm chứng. | **Bảo vệ yếu thế** — Học từ *UK Citizens Advice* | `SmartReader`, `SmartBot`, `SmartVoice TTS`, Regex Rules |
| **F4** | **Điền Đơn Giải trình / Bổ sung bằng Giọng nói 3 miền (FSM)** | **In:** CCCD (qua `VNPT eKYC`) + file ghi âm ngắn từng lượt (Push-to-Talk, 15–30s) → **Xử lý:** Máy trạng thái **FSM** hỏi từng ý ngắn (*"Bác muốn trình bày lý do gì?"*, *"Bác đã có giấy gì thay thế?"*) → **Out:** Bản nháp nội dung điền vào các trường của **Đơn giải trình / Tờ khai bổ sung**. | **Lõi (Core)** — Học từ *India Jugalbandi* | `VNPT eKYC`, `SmartVoice STT` (batch), `SmartBot` (FSM) |
| **F5** | **Vòng Đọc-lại (Read-Back), Privacy Card & Giao diện Người cao tuổi** | Trước khi quét CCCD/ghi âm: hiện **Privacy Card trực quan** (icon + đọc to *"Ảnh & giọng nói chỉ dùng để điền đơn lần này và tự xóa"*). Sau mỗi lượt nói: **`TTS` đọc lại từng thông tin quan trọng** + 2 nút lớn **`ĐÚNG RỒI`** / **`NÓI LẠI`**. Giao diện tự phóng to chữ, tương phản cao. | **An toàn & Chuẩn học thuật** — Học từ *ACM CHI/FAccT* | `SmartVoice TTS`, `SmartUX` SDK (hoặc Senior UI mode) |
| **F6** | **Cổng Kiểm định Ảnh Giấy tờ Bổ sung** *(Pre-Resubmission Gate)* | **In:** Ảnh chụp từng giấy tờ cần nộp bổ sung → **Xử lý:** `SmartReader` kiểm tra độ rõ, mất góc/mờ nhòe (qua confidence score), kiểm tra khớp đúng loại giấy tờ đang thiếu & so khớp tên/CCCD → **Out:** Báo **Đạt (xanh)** hoặc chỉ rõ lỗi đời thường (*"Ảnh bị chói góc dưới, bác chụp lại chỗ đủ sáng nhé"*) + tự nén ảnh/PDF chuẩn dung lượng. | **Giảm trả hồ sơ lần 2** — Học từ *US mRelief* | `SmartReader`, Image quality check (`Pillow`) |
| **F7** | **Xuất Gói Hồ sơ Bổ sung & Bàn giao 1 chạm (Caregiver Handoff)** | **In:** Các trường đã xác nhận + giấy tờ đã đạt kiểm định → **Out:** (1) File **Đơn giải trình/bổ sung `.docx`/`.pdf` đúng thể thức NĐ 30/2020** (có nhãn *"AI hỗ trợ soạn thảo"*), (2) Bộ PDF gộp gọn tránh lỗi timeout DVCQG, (3) **Phiếu tóm tắt 1 trang** gửi Zalo/email cho con cháu hoặc Tổ công nghệ số cộng đồng nộp giúp. | **Đầu ra "ăn ngay"** — Học từ *KlarText* & *JustFix* | `SmartVoice` Summary, `python-docx` / `reportlab` |

---

## 6. Ba Kịch bản Demo Thực tế (Đề xuất cho Proposal & MVP Vòng 2)

| Kịch bản | Tình huống người dân (đời thực Việt Nam 2026–2027) | Luồng `BìnhDân-Gov` xử lý & Giá trị tạo ra |
| :--- | :--- | :--- |
| **Kịch bản 1 (Trọng tâm Đề 04 — Đất đai sau sáp nhập)** | Bác Hùng (68 tuổi) nộp hồ sơ sang tên/cấp đổi sổ đỏ, nhận thông báo trả hồ sơ vì *“địa chỉ trên tờ khai không khớp hồ sơ gốc và thiếu bản giải trình biến động tên đơn vị hành chính”* — hạn nộp bổ sung 5 ngày. | Giải mã **Đèn Vàng (còn 5 ngày)** → 3 việc đời thường → bác nhấn mic nói lý do (*"Xã tôi mới sáp nhập năm ngoái"*) + quét CCCD `eKYC` → Read-Back đọc lại → xuất ngay **Đơn giải trình đổi tên xã sau sáp nhập chuẩn NĐ 30/2020** + kiểm tra ảnh sổ đỏ rõ nét. |
| **Kịch bản 2 (Đánh trúng pháp lý mới — TT 60/2026)** | Cô Mai (64 tuổi, giọng miền Trung) làm thủ tục hưởng trợ cấp xã hội người cao tuổi, nhận phiếu yêu cầu *“bổ sung giấy xác nhận thông tin cư trú bản giấy”*. | `SmartReader` đọc phiếu → **F2 phát hiện** giấy xác nhận cư trú thuộc diện **được miễn/tái sử dụng dữ liệu theo Thông tư 60/2026/TT-BKHCN** (nếu đã có VNeID) → đọc to hướng dẫn cho cô + soạn sẵn **Đơn đề nghị cơ quan tra cứu dữ liệu thay cho bản giấy**. |
| **Kịch bản 3 (Điểm nhấn cảm xúc — Chống lừa đảo)** | Ông Tư (72 tuổi) nhận tin nhắn/ảnh chụp thông báo giả mạo có logo cơ quan nhà nước ghi *“hồ sơ treo, chuyển 150.000đ phí xác minh vào STK cá nhân Nguyễn Văn A trong 2 giờ qua link…”*. | **F3 Anti-Scam Shield** bật **cảnh báo đỏ toàn màn hình** + đọc to giọng chậm: *“Chú ý! Đây có dấu hiệu giả mạo vì cơ quan nhà nước không thu phí vào tài khoản cá nhân. Bác tuyệt đối không chuyển tiền!”* + hiện hướng dẫn gọi tổng đài/đến Một cửa xác minh. |

---

## 7. Chỉ số Tác động Dự kiến (Impact KPIs cho Mục 2.3 — 5đ)

| Chỉ số | Hiện trạng (ước tính/giả định) | Mục tiêu với `BìnhDân-Gov` | Ghi chú giả định minh bạch |
| :--- | :--- | :--- | :--- |
| Thời gian hiểu thông báo trả hồ sơ & biết cần làm gì | 30–60 phút tự mò hoặc nửa buổi đi hỏi trực tiếp | **< 2 phút** (nghe & đọc 3 việc chính) | Tính trên thông báo 1–2 trang. |
| Thời gian soạn Đơn giải trình / bổ sung | 1–2 giờ viết tay / nhờ dịch vụ ngoài | **~3–5 phút** (nói + quét CCCD + đọc-lại) | Giảm mạnh rào cản mắt mờ, gõ chậm. |
| Tỷ lệ ảnh giấy tờ bổ sung bị lỗi mờ/mất góc/sai định dạng | Phổ biến trên phản ánh PAKN DVCQG | **Giảm ≥ 50%** lỗi nộp lại lần 2 | Nhờ cổng **F6 Pre-Check** trước khi xuất gói PDF. |
| Khả năng hiểu đúng của người cao tuổi (thử nghiệm nhỏ) | Chưa có công cụ giọng nói chuyên biệt | **≥ 85%** người thử nghiệm nhắc lại đúng việc cần làm | Đo bằng bài test nhanh trên 10–15 người cao tuổi/người thân ở Vòng 2. |
