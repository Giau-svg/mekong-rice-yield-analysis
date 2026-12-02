# Lộ trình 7 Ngày Ôn thi & Chuẩn bị Vấn đáp Đồ án (Thuần Hồi quy — Không cần biết Code Python)

> **Mục tiêu:** Trong 7 ngày nắm trọn **logic, quy trình, nghiệp vụ nông nghiệp ĐBSCL và các con số đã kiểm chứng** để tự tin **thuyết trình 15 phút + trả lời phản biện 30 phút (tổng 45 phút)** mà không cần học thuộc cú pháp code Python.  
> **Trọng tâm duy nhất:** Bài toán **Hồi quy (Regression)** theo trục thời gian — từ `Baseline (Mean Predictor / Median)` → `OLS` → `Ridge / Lasso / Huber` → `Tree / RF / GBR / SVR / MLP`.

---

## NGÀY 1 — Nắm bức tranh toàn cảnh, Đề tài & Dữ liệu (Data Card)
- **Mục tiêu hôm nay:** Trả lời trôi chảy *Mình làm bài toán gì? Dữ liệu lấy ở đâu? Tại sao chia 2 tuyến?*
- **Tài liệu đọc (30 phút):** Slide 1–3 trong [SLIDE_BAO_CAO_DO_AN_SGU.html](SLIDE_BAO_CAO_DO_AN_SGU.html) + [DATA_CARD.md](../docs/DATA_CARD.md).
- **Ý cốt lõi cần nhớ (không cần nhớ code):**
  1. Đề tài chọn **1 tác vụ duy nhất là Hồi quy** (dự báo con số liên tục `năng suất lúa tấn/ha`) và **so sánh sâu 9 họ kỹ thuật Hồi quy** trên cùng thước đo công bằng.
  2. **2 tuyến song hành:** Tuyến A (`13/13 tỉnh`, `127` ĐX + `130` HT–TĐ = `257` dòng từ NSO) và Tuyến B (`An Giang, Kiên Giang, Cần Thơ`, `90` dòng tách đủ **3 mùa vụ**, chiếm **`40,5%`** sản lượng toàn ĐBSCL) + `7` dòng OOD + `540` dòng độ nhạy lịch.
  3. **Khí tượng chuẩn không gian:** Dùng **trọng số diện tích giao cắt (Zonal GADM v4.1)** trên 21 ô lưới NASA POWER + chỉ số **ENSO (NOAA ONI)**.
  4. **Đạo đức & Quyền riêng tư:** `0%` thiếu, `0 PII` (không có dữ liệu cá nhân), giữ thật `3` dòng khuyết Cà Mau ĐX (không bịa số).
- **Tự kiểm tra cuối ngày:** Đóng tài liệu, nói lại trong 2 phút Câu hỏi 1, 2, 5 trong [BO_CAU_HOI_VA_PHAN_BIEN_VAN_DAP.md](BO_CAU_HOI_VA_PHAN_BIEN_VAN_DAP.md).

---

## NGÀY 2 — Hiểu sâu EDA: Phân bậc 3 vụ, Ngoại lệ $3\sigma$ & Nghịch lý Simpson
- **Mục tiêu hôm nay:** Kể được câu chuyện dữ liệu hấp dẫn nhất đồ án (**Nghịch lý Simpson** và **Thiên tai Bến Tre**).
- **Tài liệu đọc (35 phút):** Slide 4–5 + mở **Tab 1** của [dashboard/index.html](../dashboard/index.html) bấm thử nút chuyển đổi Nghịch lý Simpson.
- **Ý cốt lõi cần nhớ:**
  1. **Phân bậc 3 vụ:** `Đông Xuân (7,33) > Hè Thu (5,69) > Thu Đông (5,51 tấn/ha)`; Thu Đông tăng kỹ thuật nhanh nhất (`+0,078 t/ha/năm`).
  2. **Ngoại lệ $3\sigma$:** Phát hiện `4` cú sốc ven biển (`Bến Tre ĐX 2016: 0,05 [z=-5,49]`, `Bến Tre ĐX 2020: 0,04 [z=-5,50]`, `Cà Mau 2017: 3,00`) → **không xóa thiên tai thật**, mà dùng **Dual-Regime (`127` vs `125`)** + **Huber Loss**.
  3. **Nghịch lý Simpson (Đảo dấu `8/8` biến):** Gộp 3 vụ → Mưa tưởng có hại (`-0,74`), Khô nóng tưởng có lợi (`+0,88`) vì ĐX rơi vào mùa khô! Khử cố định `Tỉnh×Vụ` → Mưa thành có lợi (**`+0,37, p=0,0003`**), Mưa lớn (`+0,38`), Khô nóng thành âm.
  4. **Nút thắt riêng 3 vụ:** Đông Xuân nhạy mưa 90n tiền vụ (`+0,41`); Hè Thu sợ nắng nóng–khô (`Ngày khô -0,51, VPD -0,42`); Thu Đông sợ nhất **gió 2m (`-0,61`)**.
  5. **Đa cộng tuyến:** 12 cặp khí tượng thô trùng lặp mạnh (**VIF `53,47`**) → gộp biến **VPD** + giữ **5 biến trực giao** + phạt Ridge/Lasso → **VIF giảm còn `2,72`**.
- **Tự kiểm tra cuối ngày:** Trả lời trôi chảy Câu hỏi 3, 4, 7.

---

## NGÀY 3 — Kỷ luật Chống Leakage, Chia tập Thời gian & Kiểm định OLS (`GĐ1–GĐ4`)
- **Mục tiêu hôm nay:** Hiểu rõ vì sao thiết kế thực nghiệm của nhóm đạt chuẩn khoa học và vì sao phải vượt lên khỏi OLS cơ bản.
- **Tài liệu đọc (35 phút):** Slide 6–7 + Mục 5 & 6 trong [BAO_CAO_PHAN_TICH_VA_MO_HINH.md](../docs/BAO_CAO_PHAN_TICH_VA_MO_HINH.md).
- **Ý cốt lõi cần nhớ:**
  1. **4 chốt chặn chống leakage:** Cấm `area_ha` và `production_t`; chia `Past → Future` không shuffle (`Train 15–20`, `Expanding-CV 19–22`, khóa kín `Test 23–24`); chuẩn hóa chỉ `fit` trên Train; không nhìn trộm Test để chọn mô hình.
  2. **Kiểm định OLS GĐ1–GĐ4 (Hình `07`):**
     - `GĐ2 (Shapiro-Wilk p < 10⁻¹⁰)` bị vi phạm nặng ở Tuyến A ĐX do 2 năm mất trắng Bến Tre (loại 2 điểm làm **AIC giảm 107,8 điểm**) → lý do toán học chọn **Huber Loss**.
     - `GĐ4 (White p = 0,033)` vi phạm ở HT–TĐ → lý do báo cáo **HC3 SE**.
  3. **5 độ đo Hồi quy:** `MAE` (chính, tấn/ha, ít bị méo), `MSE`, `RMSE` (phạt lỗi lớn), `MAPE` (`%` dễ hiểu), `R²` (tỷ lệ giải thích).
- **Tự kiểm tra cuối ngày:** Trả lời trôi chảy Câu hỏi 6, 8, 9.

---

## NGÀY 4 — So sánh Đa kỹ thuật Hồi quy (Trái tim của buổi phản biện!)
- **Mục tiêu hôm nay:** Giải thích sắc bén vì sao **`Huber` & `Ridge/Lasso + Trend`** đánh bại cả Baseline, OLS lẫn `Random Forest / GBR / SVR-RBF / MLP`.
- **Tài liệu đọc (40 phút):** Slide 8–9 + mở **Tab 2** của [dashboard/index.html](../dashboard/index.html).
- **Con số vàng cần thuộc lòng (chỉ 6 con số!):**
  1. **Tuyến B Baseline:** `Mean Predictor = 0,645 CV / 0,695 Test`; `Baseline_Median = 0,262 CV / 0,300 Test`.
  2. **Tuyến B Thắng cuộc:** **`Huber+Trend` nhất CV (`0,1771`, giảm `72,5%` vs Mean Predictor, `32,5%` vs Median)**; **`Ridge/Lasso+Trend` đạt Test `0,1369–0,1374` (`MAPE 2,17%`, `R² = 0,954`, giảm `54%` lỗi)** ở cả 3 vụ (`ĐX -59,6%`, `HT -32,5%`, `TĐ -76,5%`).
  3. **Tuyến B Mô hình phức tạp thua:** `RF (0,218)` & `GBR (0,219)` không ngoại suy xu hướng tăng năm tốt bằng tuyến tính, lại chậm gấp 3× (`569 ms` vs `169 ms`); **`SVR-RBF` overfit nặng (`Train 0,078 → Test 0,337`)**!
  4. **Tuyến A 13 tỉnh ĐX:** `OLS` bị hạn mặn đánh sập (`CV 0,718`), trong khi **`Huber` thắng tuyệt đối cả 2 chế độ (`0,4482` đủ 127; `0,3519` ex-salinity 125)**.
  5. **Diễn giải hệ số:** Xu hướng năm `year_z (+0,125)` kéo tăng mạnh nhất; gió 2m (`-0,050`) và ENSO (`-0,065`) kéo giảm; mưa (`+0,017`) tác động dương.
- **Tự kiểm tra cuối ngày:** Trả lời trôi chảy Câu hỏi 10, 11, 12.

---

## NGÀY 5 — Phân tích Lỗi LOYO, Nghịch lý Bến Tre & 3 Thí nghiệm Độ nhạy
- **Mục tiêu hôm nay:** Làm chủ phần sâu nhất giúp ăn trọn điểm phân tích lỗi & thí nghiệm tự thiết kế.
- **Tài liệu đọc (35 phút):** Slide 10–11 + mở **Tab 3 & Tab 4** của Dashboard.
- **Ý cốt lõi cần nhớ:**
  1. **LOYO 10 năm (`5/5` lỗi lớn nhất ở ven biển):** Bến Tre 2020 (`-5,05`), Bến Tre 2016 (`-4,71`), Cà Mau 2017 (`-3,12`), Trà Vinh (`-2,98 / -2,12`).
  2. **Nghịch lý mưa Bến Tre (2015 vs 2020):** Cùng ONI (`+0,70` vs `+0,72`) & VPD (`0,81` vs `0,80`), **2020 mưa tiền vụ nhiều hơn 2015 tới `+44%`** (`717` vs `498 mm`), nhưng vẫn mất trắng (`0,04` vs `5,09`) → chứng minh **biến bỏ sót xâm nhập mặn thượng nguồn Mê Kông (OVB)**.
  3. **Thích ứng El Niño 2024 vs 2016:** **`12/12` tỉnh tăng năng suất ĐX** (Bến Tre `+5,04`, Trà Vinh `+2,66`) nhờ xuống giống sớm & cống ngăn mặn → giải thích vì sao `Structural+Trend` sát nút `Ridge+Trend` ở Test 23–24.
  4. **3 thí nghiệm độ nhạy:** Tham số $\alpha$ phẳng trên dải `[1; 50]` (không ăn may); lịch `±10/±15 ngày` bền trên cả 6 kịch bản (`Zonal > 1 điểm`); ngoại kiểm OOD 7 dòng giảm **`23,6%`** sai số (`0,188 → 0,144`).
- **Tự kiểm tra cuối ngày:** Trả lời trôi chảy Câu hỏi 13, 14.

---

## NGÀY 6 — Tập Demo Dashboard 2 Phút, AI Use Log & Phối hợp Giàu – An
- **Mục tiêu hôm nay:** Thuần thục thao tác Demo 2 phút (không ngập ngừng) và thống nhất khớp nối giữa 2 thành viên.
- **Thực hành (45 phút):**
  1. Mở sẵn `dashboard/index.html` trên trình duyệt, bấm thử đúng 3 bước:
     - **Tab 1 (30s):** Chọn `Bến Tre` → Bấm nút `Tương quan Thô` ↔ `Tương quan Thực` (Nghịch lý Simpson).
     - **Tab 2 (30s):** Chỉ bảng 21 mô hình + OLS GĐ1–GĐ4 + đồ thị độ nhạy $\alpha$.
     - **Tab 3 (60s):** Chọn `An Giang · Thu Đông` bấm `Gió bão mạnh` → đổi sang `Bến Tre · Đông Xuân` bấm `El Niño` để thấy thanh phân rã $\beta \cdot z$ và cảnh báo OVB mặn.
  2. Đọc lại [AI_USE_AND_CONTRIBUTION_LOG.md](../docs/AI_USE_AND_CONTRIBUTION_LOG.md) để nắm chắc phạm vi dùng AI, 3 thí nghiệm tự thiết kế và bảng phân công `50% / 50%`.
  3. Chạy thử **1 lượt thuyết trình bấm giờ** theo [SLIDE_THUYET_TRINH_DO_AN.md](SLIDE_THUYET_TRINH_DO_AN.md): Giàu đúng `6'15"`, An đúng `8'45"` (kể cả Demo).

---

## NGÀY 7 — Tổng duyệt Full 45 Phút (15' Thuyết trình + 30' Hỏi đáp Ngẫu nhiên)
- **Mục tiêu hôm nay:** Tạo phản xạ tự tin, bình tĩnh trước mọi câu hỏi khó.
- **Quy trình tổng duyệt (60 phút):**
  1. **Lượt 1 (15 phút nghiêm túc):** Trình chiếu toàn màn hình [SLIDE_BAO_CAO_DO_AN_SGU.html](SLIDE_BAO_CAO_DO_AN_SGU.html), bấm đồng hồ đúng 15 phút (dư tối đa ±30 giây), chuyển mượt sang `dashboard/index.html` ở Slide 12.
  2. **Lượt 2 (30 phút hỏi xoáy):** Hai bạn tự rút ngẫu nhiên `8–10` câu trong 16 câu phản biện để hỏi chéo nhau; đặc biệt tập chuyển sang **3 Slide Phụ lục (`B1, B2, B3`)** khi gặp câu hỏi về chọn biến, OOD hoặc AI Use Log.
  3. **Kiểm tra hậu cần trước giờ G:**
     - Sao chép cả thư mục dự án vào USB + máy tính mang đi (chạy offline 100%, không cần Wi-Fi).
     - Mở sẵn 2 tab trên trình duyệt trước khi lên bảng: Tab A = `SLIDE_BAO_CAO_DO_AN_SGU.html`, Tab B = `dashboard/index.html`.
     - Kiểm tra quyển báo cáo in 2 mặt và tệp nén nộp Classroom theo đúng quy cách.
