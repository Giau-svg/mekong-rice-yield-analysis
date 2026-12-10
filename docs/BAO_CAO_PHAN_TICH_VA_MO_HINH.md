# 1. TRANG BÌA & TÓM TẮT (ABSTRACT)

**TRƯỜNG ĐẠI HỌC SÀI GÒN — KHOA CÔNG NGHỆ THÔNG TIN**  
**ĐỒ ÁN MÔN HỌC: PHÂN TÍCH DỮ LIỆU**

- **Tên đề tài:** Phân tích mối liên hệ giữa khí tượng và năng suất lúa ở Đồng bằng sông Cửu Long theo ba mùa vụ (2015–2024)
- **Giảng viên hướng dẫn (CBGD):** Phan Thành Huấn
- **Sinh viên thực hiện:** Lê Thị Ngọc Giàu (`MSSV: 3123410088`) · Trần Ngọc An (`MSSV: 3123410004`)
- **Loại bài toán:** **Hồi quy (Regression)** trên dữ liệu bảng theo thời gian (`Past → Future`, không shuffle)
- **Mã nguồn & Sản phẩm tái lập 100%:** `scripts/run_cleaning_pipeline.ps1` · `scripts/run_eda_and_modeling.py` · `scripts/build_dashboard.py` · `notebooks/Mekong_Rice_Yield_Full_Analysis.ipynb` · `dashboard/index.html`

### Tóm tắt (Abstract)
Đồ án phân tích định lượng mối liên hệ giữa các yếu tố khí tượng theo mùa vụ và năng suất lúa (`yield_t_ha`, tấn/ha) trên toàn vùng **13/13 tỉnh Đồng bằng sông Cửu Long (ĐBSCL)** giai đoạn **2015–2024** qua hai tuyến dữ liệu song hành sạch 100% (`0%` missing): **Tuyến A** (`127` dòng Đông Xuân + `130` dòng cụm Hè Thu–Thu Đông toàn 13 tỉnh) và **Tuyến B** (`90` dòng tách riêng đủ 3 mùa vụ tại An Giang, Kiên Giang, Cần Thơ — chiếm `40,5%` sản lượng lúa toàn vùng, kèm `7` dòng ngoại kiểm địa lý OOD và `540` dòng kiểm định độ nhạy lịch thời vụ). Áp dụng chặt chẽ quy trình chống rò rỉ dữ liệu theo thời gian (`Train 2015–2020`, `Expanding-Window CV 2019–2022`, khóa kín `Test 2023–2024`), đồ án so sánh công bằng đa phương pháp trong cùng bài toán **Hồi quy** từ **Baseline (`Mean Predictor` / `Median`) → `Linear Regression (OLS)` → `Ridge / Lasso / Huber` → `Decision Tree / Random Forest / GBR / SVR / MLP`** trên 5 độ đo (`MAE`, `MSE`, `RMSE`, `MAPE`, `R²`), thời gian chạy và khả năng giải thích.

Kết quả nổi bật gồm 4 phát hiện cốt lõi: (1) **Nghịch lý Simpson**: trộn gộp 3 vụ làm đảo ngược dấu toàn bộ `8/8` biến khí tượng (`Tổng mưa`: $r_{\text{thô}} = -0{,}738 \to r_{\text{thực}} = +0{,}369, p = 0{,}0003$), chứng minh bắt buộc phải khử hiệu ứng cố định `Tỉnh × Vụ`; (2) **Chiến thắng của hồi quy điều chuẩn & bền vững trên cỡ mẫu bảng nhỏ**: trên Tuyến B, **`Huber_Anomaly_Ortho5_Trend`** dẫn đầu Expanding-CV (`MAE = 0,1771`, giảm `72,5%` so với `Mean Predictor` `0,6450` và `32,5%` so với `Baseline_Median` `0,2624`), còn **`Ridge/Lasso + Trend`** đạt Test MAE `0,1369–0,1374` (`MAPE = 2,17–2,19%`, $R^2 = 0{,}954$), vượt trội cả `OLS` thuần lẫn `Random Forest`, `GBR`, `SVR-RBF` (overfit `0,3372`) và `MLP-ReLU`; trên Tuyến A 13 tỉnh Đông Xuân, **`Huber`** thắng tuyệt đối cả 2 chế độ Dual-Regime (`0,4482` đủ 127 dòng; `0,3519` khi loại 2 điểm mất trắng); (3) **Chứng minh định lượng biến bỏ sót xâm nhập mặn (OVB)** qua phần dư LOYO 10 năm và nghịch lý mưa Bến Tre (`2020` mưa tiền vụ nhiều hơn `2015` `+44%` nhưng năng suất sập từ `5,09 → 0,04 tấn/ha`); (4) **Dịch chuyển chế độ thích ứng (El Niño 2016 vs 2024)**: `12/12` tỉnh tăng năng suất ĐX 2024 so với 2016 (phù hợp với giả thuyết bối cảnh về đẩy sớm lịch xuống giống né mặn và vận hành cống ngăn mặn; lưu ý bộ dữ liệu chưa có chuỗi ngày gieo thực tế để kiểm chứng trực tiếp). Toàn bộ kết quả được đóng gói vào Dashboard offline 4 tab (`dashboard/index.html`) cho phép tái lập và mô phỏng kịch bản What-If trực quan.

---

# 2. GIỚI THIỆU

## 2.1. Bối cảnh & Tính cấp thiết
Đồng bằng sông Cửu Long (ĐBSCL) là vựa lúa trọng điểm quốc gia với cơ cấu sản xuất đặc thù theo **ba mùa vụ rõ rệt** trong năm: **Đông Xuân** (vụ chính, nắng ráo, năng suất cao nhất nhưng chịu rủi ro xâm nhập mặn ven biển cuối mùa khô), **Hè Thu** (chuyển tiếp sang mùa mưa, dễ gặp hạn đầu vụ và nắng nóng >35°C), và **Thu Đông** (vụ mưa lũ, nhạy cảm với gió mạnh gây đổ ngã). Tuy nhiên, phần lớn phân tích đơn giản thường trộn chung dữ liệu các vụ hoặc dùng tương quan thô, dẫn đến diễn giải sai chiều tác động của thời tiết và dễ gặp hiện tượng quá khớp (*overfitting*) khi áp dụng các mô hình học máy phức tạp trên chuỗi thống kê cấp tỉnh cỡ mẫu nhỏ.

## 2.2. Mục tiêu & Loại bài toán
- **Loại bài toán:** **Hồi quy (Regression)** dự báo biến mục tiêu liên tục `yield_t_ha` (năng suất lúa, tấn/ha) trên cấu trúc dữ liệu bảng có trục thời gian.
- **Mục tiêu 1 (Khám phá & Thống kê):** Làm sạch dữ liệu đa nguồn chuẩn hóa 100%, phát hiện cấu trúc phân hóa theo mùa vụ và kiểm định 4 giả định hồi quy tuyến tính (`GĐ1–GĐ4`).
- **Mục tiêu 2 (So sánh đa phương pháp Hồi quy):** Đánh giá công bằng nhiều họ kỹ thuật hồi quy trên cùng giao thức `Past → Future` (từ `Mean Predictor` → `OLS` → `Ridge/Lasso/Huber` → `Tree/RF/GBR/SVR/MLP`), so sánh cả sai số (`MAE, MSE, RMSE, MAPE, R²`), tốc độ thực thi và khả năng giải thích.
- **Mục tiêu 3 (Phân tích lỗi, Độ nhạy & Ứng dụng):** Giải mã nguyên nhân các trường hợp mô hình sai lớn nhất (LOYO 10 năm), kiểm định độ nhạy siêu tham số $\alpha$, độ nhạy lịch thời vụ `±10/±15 ngày`, ngoại kiểm địa lý OOD và xây dựng Dashboard offline tương tác.

## 2.3. Các câu hỏi nghiên cứu (Research Questions)
1. **RQ1 (Cấu trúc mùa vụ):** Phân bố năng suất và mối liên hệ với từng yếu tố khí tượng (`nhiệt độ/VPD`, `lượng mưa`, `gió 2m`, `mưa 90 ngày tiền vụ`, `ENSO ONI`) khác nhau như thế nào giữa 3 mùa vụ `Đông Xuân`, `Hè Thu`, `Thu Đông` sau khi kiểm soát hiệu ứng cố định `Tỉnh × Vụ`?
2. **RQ2 (So sánh kỹ thuật Hồi quy):** Trên bộ dữ liệu bảng cấp tỉnh cỡ mẫu nhỏ có ngoại lệ thiên tai, họ mô hình hồi quy nào (`OLS`, `Ridge`, `Lasso`, `Huber`, `Decision Tree`, `Random Forest`, `GBR`, `SVR`, `MLP`) cân bằng tốt nhất giữa độ chính xác ngoài mẫu, độ ổn định thời gian và khả năng diễn giải?
3. **RQ3 (Phân tích lỗi & Rủi ro ven biển):** Những trường hợp nào mô hình thuần khí tượng dự báo sai lớn nhất trên 13 tỉnh ĐBSCL, nguyên nhân vật lý phía sau là gì (biến bỏ sót OVB xâm nhập mặn hay thích ứng canh tác)?
4. **RQ4 (Độ bền vững phương pháp):** Kết quả và xếp hạng mô hình có ổn định khi dịch chuyển khung lịch thời vụ (`±10/±15 ngày`), thay đổi phép gán không gian (`Zonal` vs `1 điểm`), thay đổi tham số điều chuẩn $\alpha$, và áp dụng ngoại kiểm sang các tỉnh ngoài mẫu huấn luyện không?

## 2.4. Đối tượng thụ hưởng & Phạm vi ứng dụng
| Đối tượng thụ hưởng | Nhu cầu thực tế | Đầu ra của đồ án đáp ứng | Giới hạn sử dụng |
|---|---|---|---|
| **Sinh viên, giảng viên & nhà nghiên cứu PTDL / Nông học** | Hiểu quy luật liên hệ khí tượng–năng suất 3 vụ và so sánh hiệu năng đa kỹ thuật hồi quy trên dữ liệu bảng nhỏ. | Bộ dữ liệu sạch tái lập 100%, kiểm định OLS GĐ1–GĐ4, bảng đối chiếu 21 cấu hình Tuyến B & 15 cấu hình Tuyến A, kiểm định độ nhạy toàn diện. | Phân tích **hồi cứu (reduced-form association)**, không kết luận nhân quả tuyệt đối. |
| **Cơ quan quản lý nông nghiệp & khuyến nông địa phương** | Nhận diện nút thắt thời tiết riêng của từng vụ và vùng rủi ro thiên tai ven biển cần bổ sung quan trắc mặn. | Bản đồ phần dư LOYO 10 năm, bằng chứng OVB hạn mặn ven biển (`Bến Tre`, `Trà Vinh`, `Cà Mau`) và Dashboard mô phỏng kịch bản What-If. | Chỉ mang tính **tham khảo hỗ trợ ra quyết định**, không thay thế bản tin thủy văn – khuyến cáo chính thức. |
| **Doanh nghiệp thu mua & chuỗi cung ứng lúa gạo ĐBSCL** | Nắm quy luật phân bậc năng suất 3 vụ (`ĐX > HT > TĐ`), xu hướng tăng kỹ thuật theo năm và biên độ dao động vùng. | Thống kê 10 năm đủ 13/13 tỉnh, mô hình dự báo giảm `52–54%` sai số Test so với Baseline trung vị trên vùng lõi `40,5%` sản lượng. | Cần kết hợp thêm dự báo khí tượng dài hạn và thông tin giống lúa khi lập kế hoạch trước thu hoạch. |

---

# 3. DỮ LIỆU & DATA CARD

Chi tiết đầy đủ xem tại [DATA_CARD.md](DATA_CARD.md) và [DATA_DICTIONARY.md](DATA_DICTIONARY.md). Dưới đây là tóm tắt các đặc điểm cốt lõi của bộ dữ liệu sạch đã vượt qua cổng kiểm toán tự động (`docs/cleaning_verification_report.json`: `cleaning_verification_passed = true`, `0%` giá trị khuyết):

## 3.1. Nguồn dữ liệu đa nguồn & Thiết kế 2 tuyến song hành
- **Thống kê năng suất lúa (`yield_t_ha`):** Trích xuất trực tiếp từ Niên giám Thống kê (NGTK) Quốc gia của Cục Thống kê Việt Nam (`NSO/GSO`, 2015–2024, đã nâng cấp số liệu 2019 từ sơ bộ sang chính thức theo NGTK 2021) và NGTK cấp tỉnh (`An Giang`, `Kiên Giang`, `Cần Thơ`, kèm `Tiền Giang`, `Vĩnh Long`, `Cà Mau`), lưu dấu vết mã băm `SHA-256`.
- **Khí tượng bề mặt & Không gian:** Chuỗi ngày `2014–2024` (giờ địa phương `LST`) từ **NASA POWER Agroclimatology (MERRA-2, 21 ô lưới đất liền)** được tổng hợp theo phương pháp **trung bình trọng số diện tích giao cắt (`area-weighted zonal mean`)** bằng ranh giới hành chính **GADM v4.1**, cắt theo **khung tham chiếu thời vụ theo 3 tiểu vùng do nhóm xây dựng** (`107–124 ngày` với vụ đơn, `190–215 ngày` với cụm HT–TĐ; tổng hợp từ `17` bản ghi trích xuất từ `9` nguồn tài liệu về khung thời vụ, tiến độ sản xuất và thời gian sinh trưởng như giống BL9 `100–105 ngày`). Nhóm chưa thu thập được chuỗi ngày gieo–thu hoạch thực tế đầy đủ cho từng tỉnh–năm–vụ giai đoạn `2015–2024`.
- **Tín hiệu ENSO quy mô lưu vực:** Chỉ số **Oceanic Niño Index (`ONI`)** của **NOAA PSL** tại cửa sổ tiền vụ (`oni_pre_season`).

| Tuyến dữ liệu (cùng thuộc phạm vi chính `DeTaiPTDL.pdf`) | Tệp chuẩn trong `data/processed/` | Quy mô (`n`) | Phạm vi & Mục đích phân tích |
|---|---|---:|---|
| **Tuyến A — Toàn vùng 13 tỉnh (Đông Xuân)** | `tier2_delta13_dong_xuan_model_ready.csv` | `127` | 13/13 tỉnh ĐBSCL, 2015–2024 (khuyết thật 3 dòng Cà Mau ngừng/mất trắng ĐX); đánh giá **Dual-Regime (`127` vs `125`)** & phân rã phần dư LOYO 10 năm |
| **Tuyến A — Toàn vùng 13 tỉnh (Cụm HT–TĐ)** | `tier2_delta13_combined_ht_td_model_ready.csv` | `130` | 13/13 tỉnh ĐBSCL, 2015–2024; kiểm chứng năng suất cụm vụ mùa mưa trên toàn vùng |
| **Tuyến B — Tách riêng 3 mùa vụ** | `tier1_core_3seasons_model_ready.csv` | `90` | `An Giang`, `Kiên Giang`, `Cần Thơ` (`3 tỉnh × 10 năm × 3 vụ`, chiếm **40,5% sản lượng lúa ĐBSCL**); so sánh sâu 3 vụ & Nghịch lý Simpson |
| **Ngoại kiểm địa lý (External OOD)** | `external_ood_7rows_supplemental.csv` | `7` | `Tiền Giang`, `Vĩnh Long`, `Cà Mau` (vùng giữa & ven biển) kiểm tra tổng quát hóa không gian |
| **Kiểm định độ nhạy lịch & không gian** | `tier1_sensitivity_calendar_and_spatial.csv` | `540` | `6 kịch bản đặc trưng × cùng 90 quan sát Tuyến B`: dịch đều cửa sổ `{0, ±10, ±15 ngày}` và `Zonal` vs `1 điểm` |

## 3.2. Đơn vị quan sát, Biến mục tiêu & Quyền riêng tư / Đạo đức
- **Đơn vị quan sát:** `1 dòng = 1 Tỉnh × 1 Năm thu hoạch × 1 Mùa vụ`.
- **Biến mục tiêu ($y$):** `yield_t_ha` (tấn/ha, quy đổi `tạ/ha ÷ 10`).
- **Quyền riêng tư & Đạo đức (`0` PII):** Dữ liệu hoàn toàn ở cấp tổng hợp hành chính tỉnh và lưới vệ tinh công khai, **không chứa bất kỳ dữ liệu cá nhân (PII)** nào. Mọi ngoại lệ thiên tai đều được giữ trung thực kèm cờ kiểm toán (`domain_outlier_flag`), tuyệt đối không xóa dữ liệu để làm đẹp chỉ số; báo cáo và Dashboard đều gắn cảnh báo rõ phạm vi tham khảo học thuật, tránh ngụy biện sinh thái (*ecological fallacy*).

---

# 4. KHÁM PHÁ DỮ LIỆU (EDA)

## 4.1. Phân bố năng suất theo 3 mùa vụ và 13 tỉnh ĐBSCL (Hình `01`)
- **Phân bậc rõ rệt giữa 3 mùa vụ trên Tuyến B (`n = 90`):**
  - **Đông Xuân:** Trung bình `7,223`, trung vị `7,329` tấn/ha (`min 6,024` – `max 7,750`).
  - **Hè Thu:** Trung bình `5,692`, trung vị `5,689` tấn/ha (`min 5,112` – `max 6,133`).
  - **Thu Đông:** Trung bình `5,467`, trung vị `5,505` tấn/ha (`min 4,650` – `max 6,239`), nhưng có **tốc độ tăng cấu trúc theo năm nhanh nhất (`+0,078 tấn/ha/năm`)** nhờ mở rộng đê bao khép kín và giống lúa ngắn ngày.
- **Phân hóa không gian trên 13 tỉnh Đông Xuân (`n = 127`):** Nhóm thượng nguồn và giữa đồng (`An Giang`, `Kiên Giang`, `Cần Thơ`, `Đồng Tháp`, `Hậu Giang`, `Bạc Liêu`, `Sóc Trăng`) ổn định quanh `6,6–7,5 tấn/ha`; ngược lại các tỉnh ven biển cửa sông (`Bến Tre`, `Cà Mau`, `Trà Vinh`) có đuôi phân bố lệch trái cực mạnh trong các năm hạn mặn.

![Hình 01: Phân bố năng suất 3 vụ và 13 tỉnh ĐBSCL](../results/figures/01_eda_yield_by_season_and_province.png)

## 4.2. Phát hiện ngoại lệ theo quy tắc $3\sigma$ (`results/metrics/eda_3sigma_outliers_audit.csv`)
Kiểm định $Z$-score ($|z| > 3$) trên toàn bộ 3 bảng chính phát hiện chính xác **4 sự kiện ngoại lệ năng suất** (và **0 điểm** trên Tuyến B thượng nguồn):
1. **Bến Tre — Đông Xuân 2016:** `0,05 tấn/ha` (**$z = -5{,}494$**) — đợt hạn mặn lịch sử 2015–2016.
2. **Bến Tre — Đông Xuân 2020:** `0,04 tấn/ha` (**$z = -5{,}502$**) — đợt hạn mặn lịch sử 2019–2020.
3. **Cà Mau — Đông Xuân 2017:** `3,00 tấn/ha` (**$z = -3{,}034$**).
4. **Bến Tre — Hè Thu–Thu Đông 2020:** `3,47 tấn/ha` (**$z = -3{,}423$**).

## 4.3. Đa cộng tuyến ban đầu & Phát hiện KDD: Nghịch lý Simpson (Hình `02`)
- **Đa cộng tuyến cực nghiêm trọng ở tập khí tượng thô:** `12` cặp biến khí tượng có $|r| \ge 0{,}79$ (`Tmax ↔ Ngày >35°C`: $r = 0{,}962$; `Tổng mưa ↔ Ngày khô`: $r = -0{,}924$), đẩy **VIF cực đại lên `53,47`** (`≫ 10`), chắc chắn làm bất ổn hệ số hồi quy tuyến tính nếu không xử lý.
- **Phát hiện KDD — Nghịch lý Simpson (`results/metrics/eda_simpson_paradox_summary.csv`):**
  - Khi tính tương quan thô gộp cả 3 vụ (`n = 90`), dữ liệu tạo ảo giác phản trực giác nông học: `Tổng mưa` ($r_{\text{thô}} = -0{,}7378$), `Mưa lớn >20mm` ($-0{,}5802$), `Độ ẩm RH` ($-0{,}6264$) tương quan **âm**, trong khi `Ngày khô <1mm` ($+0{,}8810$), `VPD` ($+0{,}4900$), `Ngày >35°C` ($+0{,}4750$) lại tương quan **dương** — chỉ vì vụ Đông Xuân năng suất cao nhất rơi vào mùa khô!
  - **Sau khi khử hiệu ứng cố định `Tỉnh × Vụ`, toàn bộ `8/8` biến khí tượng ĐẢO NGƯỢC DẤU hoàn toàn:** `Tổng mưa` đảo **$-0{,}7378 \to +0{,}3691$** ($p = 0{,}0003$), `Ngày mưa lớn >20mm` đảo **$-0{,}5802 \to +0{,}3809$** ($p = 0{,}0002$), `Ngày khô <1mm` đảo $+0{,}8810 \to -0{,}0926$, `VPD` đảo $+0{,}4900 \to -0{,}1598$, `Độ ẩm RH` đảo $-0{,}6264 \to +0{,}1586$.
- **Khác biệt nút thắt khí tượng theo từng mùa vụ (sau khử `Tỉnh × Vụ`, Hình `02B`):**
  - *Đông Xuân:* Nhạy rõ với **mưa 90 ngày tiền vụ** ($r = +0{,}41$, tạo nguồn trữ ngọt đầu vụ) và **ENSO ONI** ($r = -0{,}20$).
  - *Hè Thu:* Nhạy mạnh với **stress nắng nóng & khô hạn**: tổng mưa ($r = +0{,}54$), độ ẩm RH ($r = +0{,}46$), số ngày khô ($r = -0{,}51$), VPD ($r = -0{,}42$), số ngày >35°C ($r = -0{,}36$).
  - *Thu Đông:* Nhạy mạnh nhất với **tốc độ gió 2m** ($r = -0{,}61$, rủi ro gió bão gây đổ ngã lúa cuối vụ) và VPD ($r = -0{,}56$).

![Hình 02: Đa cộng tuyến thô & Nghịch lý Simpson theo 3 mùa vụ](../results/figures/02_eda_collinearity_and_within_corr.png)

---

# 5. TIỀN XỬ LÝ DỮ LIỆU

Chi tiết 6 quyết định làm sạch và kiểm toán công thức lưu tại [QUYET_DINH_LAM_SACH.md](QUYET_DINH_LAM_SACH.md). Các xử lý kỹ thuật cốt lõi trước khi đưa vào hồi quy gồm:
1. **Làm sạch, đồng nhất đơn vị & kiểm toán công thức (`scripts/run_cleaning_pipeline.ps1`):** Quy đổi toàn bộ năng suất sang `tấn/ha`, diện tích sang `ha`, sản lượng sang `tấn`; nâng cấp dữ liệu năm 2019 từ sơ bộ lên chính thức (NGTK 2021); kiểm tra đẳng thức `Sản lượng ≈ Diện tích × Năng suất` đạt `100%` trong biên làm tròn nguồn; **giữ nguyên 3 dòng khuyết thật của Cà Mau ĐX** (không nội suy giả mạo).
2. **Chống rò rỉ dữ liệu tuyệt đối (Anti-Leakage):**
   - Cấm đưa `area_ha` và `production_t` vào ma trận đầu vào $X$ (tránh công thức vòng lặp $y = \text{Prod}/\text{Area}$).
   - Mọi tham số tiền xử lý (`trung vị nhóm Tỉnh×Vụ`, `độ lệch chuẩn std`, `giá trị trung bình năm`) chỉ được tính (**fit**) trên tập `train` quá khứ rồi mới áp dụng (**transform**) sang `val` và `test`.
3. **Xử lý ngoại lệ theo nghiệp vụ (không xóa mù quáng):** Gắn cờ `domain_outlier_flag = extreme_salinity_crop_failure` cho `Bến Tre ĐX 2016` và `2020`, đánh giá song song theo cơ chế **Dual-Regime (`127` dòng đầy đủ vs `125` dòng loại 2 điểm mất trắng)** và sử dụng hàm mất mát vững **Huber Loss**.
4. **Mã hóa biến phân loại & Khử hiệu ứng cố định:** Không dùng `LabelEncoder` cho `province_id` và `season` (tránh gán thứ tự số học giả); áp dụng **Fixed-Effects Centering** (dự báo độ lệch năng suất $\Delta y = y - \text{Median}_{\text{Tỉnh,Vụ}}$ theo độ lệch khí tượng chuẩn hóa $z$) và **One-Hot Encoding** cho mô hình trực tiếp (`Shallow_RF_Direct`, `OLS Direct`).
5. **Khắc phục đa cộng tuyến & Chọn đặc trưng (3 chiến lược đồng bộ):**
   - *Tạo đặc trưng tổng hợp vật lý:* Sử dụng **`VPD`** (áp suất hơi bão hòa thiếu hụt) kết hợp phi tuyến giữa nhiệt độ và độ ẩm.
   - *Chọn tập trực giao 5 biến vật lý (`PARSIMONIOUS_METEO`):* `vpd_mean_kpa`, `precip_total_mm`, `ws2m_mean_ms`, `pre_season_rain_90d_mm`, `oni_pre_season` → hạ **VIF cực đại từ `53,47` xuống `3,55` (thô) và `2,72` (sau khử `Tỉnh×Vụ`)**.
   - *Đối chiếu với các thuật toán chọn biến tự động (`results/metrics/feature_selection_stepwise_comparison.csv`, Tuyến B dev `2015–2022`):*

| Phương pháp chọn biến | Số biến | Adj. $R^2$ | AIC | BIC | Max VIF | OLS CV MAE | Ridge CV MAE | Ridge Test MAE | Nhận định |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Full_Candidate_10Weather_Plus_Year` | 11 | `0,4995` | `-10,13` | `17,20` | **`353,84`** | `0,2520` | `0,1866` | `0,1880` | Đa cộng tuyến cực nặng, OLS bất ổn |
| `Forward_Selection_AIC` | 6 | `0,5177` | `-17,02` | `-1,08` | `13,61` | `0,2347` | `0,1868` | `0,1612` | Còn `VIF > 10` |
| `Backward_Elimination (p ≤ 0,05)` | 3 | `0,4869` | `-15,33` | **`-6,22`** | `18,34` | **`0,1623`** | `0,2065` | **`0,1320`** | Gọn BIC nhưng cặp biến còn `VIF > 10` |
| `Stepwise_Bidirectional_AIC` | 4 | `0,5088` | **`-17,53`** | `-6,14` | `6,52` | `0,1692` | `0,1935` | `0,1460` | Cân bằng tốt AIC & VIF |
| **`Domain_Orthogonal_5_Plus_Year`** | 6 | `0,3744` | `1,71` | `17,64` | **`3,43`** | `0,1993` | `0,1881`* | **`0,1369`**\* | Trực giao vật lý sạch nhất (`VIF=3,43`), ổn định cao nhất khi kết hợp `Ridge/Huber` |

*(\*Kết quả khi tối ưu `alpha` theo lưới trên Expanding-CV trong `run_eda_and_modeling.py`: `Huber_Anomaly_Ortho5_Trend` đạt CV = `0,1771`, `Ridge` đạt Test = `0,1369`.)*

---

# 6. PHƯƠNG PHÁP & THIẾT LẬP THỰC NGHIỆM

## 6.1. Giao thức chia dữ liệu theo thời gian & Tiêu chí tái lập
- **Chia tập Past → Future (tuyệt đối không shuffle):**
  - `Train`: `2015–2020` (`54` dòng Tuyến B; `75/78` dòng Tuyến A)
  - `Validation`: `2021–2022` (`18` dòng Tuyến B; `26` dòng Tuyến A) kết hợp **Expanding-Window Cross-Validation** (`4` fold trượt tăng dần: huấn luyện `< t`, đánh giá tại năm `t ∈ {2019, 2020, 2021, 2022}`) để chọn siêu tham số và chọn mô hình.
  - `Test khóa kín`: `2023–2024` (`18` dòng Tuyến B; `26` dòng Tuyến A) — chỉ mở duy nhất 1 lần cuối cùng để đánh giá khách quan.
- **Cố định môi trường tái lập (`results/metrics/master_analysis_summary.json`):** `RANDOM_SEED = 42`, `Python 3.10.9`, `numpy 2.2.5`, `pandas 2.2.3`, `scipy 1.15.3`, `scikit-learn 1.7.2`, `matplotlib 3.10.3`, `seaborn 0.13.2`.

## 6.2. Hệ thống các phương pháp Hồi quy so sánh công bằng (cùng tập dữ liệu, cùng protocol)
Triển khai đúng lộ trình từ cơ sở đến nâng cao trong cùng bài toán **Hồi quy**:
1. **Nhóm Baseline chuẩn (3 mức):** `Baseline_Global_Mean` (*Mean Predictor* toàn cục), `Baseline_Mean_Group` (trung bình theo Tỉnh–Vụ), `Baseline_Median` (trung vị theo Tỉnh–Vụ) và `Structural_FE_Plus_Trend` (trung vị + xu hướng năm, không khí tượng — làm đối chứng *ablation*).
2. **Hồi quy Tuyến tính cơ bản:** `OLS (Linear Regression)` trên 4 biến cốt lõi (`Core4`) và 5 biến trực giao + xu hướng năm (`Ortho5_Trend`).
3. **Hồi quy Tuyến tính Điều chuẩn & Bền vững ngoại lệ:** `Ridge (L2)`, `Lasso (L1)`, `Huber Regressor` (bền vững với ngoại lệ đuôi nặng, tuning lưới `α` và `ε`).
4. **Họ Cây quyết định & Tổ hợp (Tree / Ensemble):** `Decision Tree (CART)`, `Random Forest` (cả bản trực tiếp `Direct` và bản khử cố định `Anomaly + Trend`, `200` cây nông kiểm soát `max_depth`), `Gradient Boosting Regressor (GBR)`.
5. **Họ Phi tuyến (Kernel & Neural):** `SVR` (so sánh `Linear kernel` vs `RBF kernel`) và Mạng nơ-ron `MLP Regressor` (so sánh hàm kích hoạt `ReLU` vs `Tanh`, phạt L2).

## 6.3. Bộ độ đo đánh giá Hồi quy & Chuỗi thời gian
Đánh giá đồng thời bằng **5 độ đo định lượng chuẩn** cùng kiểm định **Paired Bootstrap 95% CI** (`2.000` lần lấy mẫu lặp so với `Baseline_Median`), thời gian thực thi (`fit_predict_time_ms`), độ phức tạp và khả năng giải thích:
- **MAE:** $\text{MAE} = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|$ *(độ đo chính chọn mô hình, đơn vị tấn/ha, ít bị kéo lệch bởi 1 điểm thiên tai)*
- **MSE:** $\text{MSE} = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2$
- **RMSE:** $\text{RMSE} = \sqrt{\text{MSE}}$ *(phạt nặng sai số lớn)*
- **MAPE:** $\text{MAPE} = \frac{100\%}{n}\sum_{i=1}^{n}\left|\frac{y_i - \hat{y}_i}{y_i}\right|$ *(sai số tương đối theo %)*
- **$R^2$:** $R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ *(tỷ lệ phương sai giải thích được)*

## 6.4. Kiểm định 4 Giả định Hồi quy Tuyến tính OLS (GĐ1–GĐ4, Hình `07`)
Trước khi tin vào `OLS`, nhóm kiểm định chặt chẽ 4 giả định kinh điển (`results/metrics/ols_assumptions_diagnostics_gd1_to_gd4.csv`):

| Mô hình OLS kiểm định | $n$ | $R^2$ | Adj. $R^2$ | **GĐ1: F-test ($p$)** | **GĐ2: Shapiro ($p$)** | **GĐ3: Max VIF** | **GĐ4: BP ($p$)** | **GĐ4: White ($p$)** | **AIC** | Nhận định thống kê |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `TrackB_Direct_OneHot` | 90 | `0,9137` | `0,9027` | `<0,0001` (Đạt) | `0,1412` (Đạt) | `11,28` (Vượt 10) | `0,0806` (Đạt) | `0,1281` (Đạt) | `29,04` | Biến giả vụ cộng tuyến với khí tượng |
| `TrackB_FE_Demeaned` | 90 | `0,4920` | `0,4553` | `<0,0001` (Đạt) | `0,0001` (Đuôi nhẹ) | **`2,90` (Đạt)** | `0,3695` (Đạt) | `0,1915` (Đạt) | **`-6,08`** | Triệt tiêu đa cộng tuyến (`VIF=2,90`), `year_z` ($p<0{,}001$) & `vpd` ($p=0{,}025$) có ý nghĩa |
| `TrackA_DX_Full` *(đủ 127)* | 127 | `0,2280` | `0,1894` | `0,00002` (Đạt) | **`<1e-10` (Vi phạm nặng)** | `6,35` (Đạt) | `0,2276` (Đạt) | `0,4628` (Đạt) | `273,28` | **Cơ sở chọn Huber:** 2 năm mất trắng Bến Tre phá vỡ phân phối chuẩn phần dư |
| `TrackA_DX_ExSalinity` *(125)* | 125 | `0,2724` | `0,2354` | `<0,00001` (Đạt) | `<0,0001` (Đuôi TV/CM) | `6,29` (Đạt) | `0,8626` (Đạt) | `0,9281` (Đạt) | **`165,46`** | Bỏ 2 năm mất trắng làm **AIC giảm mạnh `107,8` điểm**, `ws2m` ($p=0{,}034$) & `year_z` ($p<0{,}001$) vững dưới `HC3` |
| `TrackA_HTTD` *(130)* | 130 | `0,4762` | `0,4507` | `<0,0001` (Đạt) | `0,0004` (Vi phạm) | `3,59` (Đạt) | `0,1407` (Đạt) | **`0,0334` (Vi phạm)** | `-54,81` | **Cơ sở dùng HC3 SE:** White test phát hiện phương sai thay đổi ($p = 0{,}033$) |

![Hình 07: Kiểm định 4 Giả định OLS GĐ1–GĐ4](../results/figures/07_ols_assumptions_diagnostics_gd1_gd4.png)

---

# 7. KẾT QUẢ & SO SÁNH ĐA PHƯƠNG PHÁP HỒI QUY

## 7.1. Kết quả trên Tuyến B — 3 mùa vụ tách riêng (`n = 90`, 21 cấu hình Hồi quy, Hình `03A–B`)
*(Bảng đầy đủ 21 cấu hình cùng khoảng tin cậy Paired Bootstrap 95% lưu tại `results/metrics/track_b_3seasons_model_comparison.csv`.)*

| Nhóm kỹ thuật | Mô hình cụ thể | **Exp-CV MAE (19–22)** | **Test MAE (23–24)** | Test MSE | Test RMSE | **MAPE (%)** | **Test $R^2$** | Thời gian (ms) | Khả năng giải thích |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Baseline (Poster)** | `Baseline_Global_Mean` *(Mean Predictor)* | 0,6450 | 0,6952 | 0,8399 | 0,9164 | 10,06% | -0,1452 | 0,1 | Cao (1 hằng số) |
| **Baseline nhóm** | `Baseline_Mean_Group` | 0,2936 | 0,3263 | 0,1446 | 0,3802 | 5,03% | 0,8029 | 12,2 | Cao (TB Tỉnh–Vụ) |
| **Baseline nhóm** | `Baseline_Median` *(Mốc đối chứng)* | 0,2624 | 0,3002 | 0,1156 | 0,3400 | 4,69% | 0,8424 | 11,0 | Cao (Trung vị Tỉnh–Vụ) |
| **Ablation cấu trúc** | `Structural_FE_Plus_Trend` *(Không KT)* | 0,1988 | **0,1335** | 0,0283 | 0,1681 | 2,13% | 0,9615 | 20,6 | Cao (Hệ số năm) |
| **Linear (OLS)** | `OLS_Anomaly_Core4` *(Không trend/reg.)* | 0,2303 | 0,4220 | 0,2188 | 0,4678 | 6,83% | 0,7016 | 136,2 | Cao (Hệ số tuyến tính) |
| **Linear (OLS)** | `OLS_Anomaly_Ortho5_Trend` | 0,1993 | 0,1565 | 0,0437 | 0,2089 | 2,51% | 0,9405 | 156,9 | Cao (Hệ số + t/p-value) |
| **Ridge (L2)** | `Ridge_Anomaly_Ortho5_Trend` | 0,1881 | **0,1369** | 0,0339 | 0,1842 | **2,17%** | **0,9538** | 169,0 | Cao (Hệ số co L2) |
| **Lasso (L1)** | `Lasso_Anomaly_Ortho5_Trend` | 0,1867 | **0,1374** | 0,0339 | 0,1841 | **2,19%** | **0,9538** | 158,8 | Rất cao (Chọn biến L1) |
| **Huber (Robust)** | **`Huber_Anomaly_Ortho5_Trend`** *(Nhất CV)* | **0,1771** | **0,1447** | 0,0374 | 0,1935 | **2,25%** | **0,9490** | 191,0 | Cao (Hệ số vững ngoại lệ) |
| **Decision Tree** | `DecisionTree_Anomaly_Trend` | 0,1787 | 0,1931 | 0,0515 | 0,2269 | 3,06% | 0,9298 | 163,7 | Cao (Quy tắc nhánh cây) |
| **Random Forest** | `Shallow_RF_Direct` *(Không khử cố định)* | 0,2755 | 0,3247 | 0,1406 | 0,3749 | 4,92% | 0,8083 | 390,8 | Trung bình |
| **Random Forest** | `Shallow_RF_Anomaly_Trend` *(200 cây)* | 0,2285 | 0,2180 | 0,0671 | 0,2591 | 3,42% | 0,9085 | 569,3 | Trung bình (Feature imp.) |
| **Gradient Boosting** | `GBR_Anomaly_Trend` | 0,2226 | 0,2186 | 0,0650 | 0,2550 | 3,41% | 0,9114 | 161,6 | Trung bình (Feature imp.) |
| **SVR (Linear)** | `SVR_Linear_Anomaly_Trend` | 0,1797 | 0,1556 | 0,0410 | 0,2025 | 2,41% | 0,9441 | 161,9 | Cao (Siêu phẳng tuyến tính) |
| **SVR (RBF)** | `SVR_RBF_Anomaly_Trend` *(Overfit nặng)* | 0,1956 | **0,3372** | 0,1460 | 0,3820 | 5,25% | 0,8010 | 155,9 | Thấp (Hộp đen phi tuyến) |
| **ANN (MLP)** | `MLP_ReLU_Anomaly_Trend` | 0,2143 | 0,1728 | 0,0505 | 0,2246 | 2,65% | 0,9312 | 341,5 | Thấp (Hộp đen ANN) |
| **ANN (MLP)** | `MLP_Tanh_Anomaly_Trend` | 0,2061 | 0,1237 | 0,0272 | 0,1649 | 1,97% | 0,9629 | 206,7 | Thấp (Hộp đen ANN) |

**Nhận xét so sánh đa phương pháp trên Tuyến B:**
- **Chọn mô hình tối ưu theo kỷ luật chống nhìn trộm Test (Expanding-CV):** **`Huber_Anomaly_Ortho5_Trend`** (`CV MAE = 0,1771`, `95% CI Δ vs Baseline_Median = [-0,1248; -0,0450]` hoàn toàn nằm dưới `0`) đứng đầu toàn bộ 21 cấu hình, theo sát là **`Lasso` (`0,1867`)** và **`Ridge` (`0,1881`)**. Khi mở khóa Test `2023–2024`, nhóm này đạt `Test MAE = 0,1369–0,1447` (`MAPE = 2,17–2,25%`, $R^2 = 0{,}949–0{,}954$), giảm **`79–80%`** sai số so với `Mean Predictor` (`0,6952`) và **`52–54%`** so với `Baseline_Median` (`0,3002`).
- **Hiệu quả phân tách theo từng mùa vụ (`results/metrics/track_b_test_error_breakdown.csv`):** So với `Baseline_Median`, nhóm `Ridge/Huber+Trend` giảm sai số mạnh ở cả 3 vụ: **Đông Xuân** `0,3607 → 0,1457` (`-59,6%`), **Hè Thu** `0,2058 → 0,1390` (`-32,5%`), **Thu Đông** `0,3342 → 0,0787` (`-76,5%`).
- **So sánh hiệu năng – tốc độ – khả năng giải thích giữa các họ thuật toán:**
  - *Họ Cây & Boosting (`DT`, `RF`, `GBR`):* Bản chất chia bậc thang không ngoại suy được xu hướng tăng tuyến tính của năm `2023–2024` (`Test MAE = 0,193–0,219`), đồng thời `Random Forest` chậm hơn `Ridge/Huber` **3 lần** (`569 ms` vs `169–191 ms`).
  - *Họ Kernel (`SVR`):* `SVR_Linear` (`CV = 0,1797`, `Test = 0,1556`) vượt trội hẳn `SVR_RBF` (`Train = 0,0780` nhưng `Test = 0,3372` — bằng chứng kinh điển của **overfitting** khi dùng kernel phi tuyến trên cỡ mẫu `n = 72` dev).
  - *Họ Mạng nơ-ron (`MLP`):* Kém ổn định hơn trên Expanding-CV (`0,206–0,214`), chạy chậm hơn (`207–341 ms`) và mang tính hộp đen; `MLP_Tanh` đạt Test thấp (`0,1237`) nhờ hàm `tanh` bị phạt L2 suy biến gần về đường tuyến tính mượt nhưng không được chọn làm mô hình chính vì không vượt `Huber` trên CV.

## 7.2. Kết quả trên Tuyến A — Toàn vùng 13/13 tỉnh ĐBSCL (Dual-Regime, Hình `03C`)
*(Bảng đầy đủ 44 dòng cả 3 bộ dữ liệu lưu tại `results/metrics/track_a_delta13_model_comparison.csv`.)*

| Mô hình Hồi quy (Tuyến A) | **ĐX Đủ 127 — Exp-CV MAE** | ĐX Đủ 127 — Test MAE | ĐX Đủ 127 — MAPE | **ĐX Ex-Salinity 125 — Exp-CV MAE** | ĐX 125 — Test MAE | **Cụm HT–TĐ 130 — Exp-CV MAE** | HT–TĐ 130 — Test MAE |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Baseline_Global_Mean` | 0,8442 | 0,7377 | 10,62% | 0,6718 | 0,6621 | 0,5102 | 0,4606 |
| `Baseline_Median_Prov` | 0,5070 | 0,3019 | 4,35% | 0,4158 | 0,2915 | 0,2450 | 0,2919 |
| `OLS_Anomaly_Weather` | **0,7180** | 0,6840 | 9,90% | 0,5053 | 0,6436 | 0,1953 | 0,3629 |
| `Ridge_Anomaly_Weather` | 0,5856 | 0,5002 | 7,22% | 0,4316 | 0,4552 | **0,1883** | 0,3585 |
| `Lasso_Anomaly_Weather` | 0,6239 | 0,5692 | 8,21% | 0,4318 | 0,5226 | 0,1955 | 0,3483 |
| **`Huber_Anomaly_Weather`** | **0,4482** | 0,4086 | 5,96% | 0,3552 | 0,4058 | 0,1936 | 0,3256 |
| **`Huber_Anomaly_Weather_Trend`** | 0,4524 | **0,3268** | **4,76%** | **0,3519** | **0,3262** | 0,1904 | **0,2145** |
| `DecisionTree_Anomaly` | 0,5572 | 0,4182 | 6,08% | 0,3756 | 0,3066 | 0,2027 | 0,3861 |
| `Shallow_RF_Anomaly` | 0,5280 | 0,4314 | 6,24% | 0,4128 | 0,3599 | 0,2061 | 0,3788 |
| `GBR_Anomaly` | 0,5050 | 0,4227 | 6,11% | 0,3975 | 0,3910 | 0,1927 | 0,3270 |
| `SVR_RBF_Anomaly` | 0,4872 | 0,3537 | 5,12% | 0,3881 | 0,3528 | 0,2432 | 0,3217 |
| `MLP_ReLU_Anomaly` | 0,6108 | 0,5056 | 7,30% | 0,4636 | 0,4185 | 0,2020 | 0,3736 |

- **Khẳng định giá trị của Huber Loss trên dữ liệu thực tế có thiên tai:** Trên Đông Xuân 13 tỉnh đầy đủ (`n = 127`), `OLS` thuần bị 2 cú sốc hạn mặn Bến Tre kéo hỏng hoàn toàn (`CV = 0,7180`, tệ hơn cả `Baseline_Median_Prov = 0,5070` tới `+41,6%`). Ngược lại, **`Huber_Anomaly_Weather` (`CV = 0,4482`)** thắng toàn diện mọi họ thuật toán (giảm `11,6%` so với Baseline trung vị và `37,6%` so với OLS), và tiếp tục giữ ngôi đầu ở chế độ Ex-Salinity 125 (`Huber+Trend = 0,3519`, giảm `15,4%`).
- Trên cụm **Hè Thu–Thu Đông 13 tỉnh (`n = 130`)**, **`Ridge` (`CV = 0,1883`)** và **`Huber+Trend` (`CV = 0,1904`, `Test = 0,2145`, `MAPE = 3,88%`)** dẫn đầu toàn bảng.

![Hình 03: So sánh đa phương pháp Hồi quy trên Tuyến B và Tuyến A](../results/figures/03_model_comparison_tier1_and_tier2.png)

---

# 8. PHÂN TÍCH LỖI, ĐỘ NHẠY & THẢO LUẬN

## 8.1. Phân tích lỗi LOYO 10 năm & Chứng minh OVB Xâm nhập mặn (Hình `05`)
Huấn luyện kiểm tra chéo loại trừ từng năm (**Leave-One-Year-Out — LOYO**) trên cả 10 năm Đông Xuân 13 tỉnh (`results/metrics/track_a_dx_loyo_residuals_attribution.csv`) chỉ ra **5/5 sai số âm lớn nhất toàn vùng tập trung 100% tại 3 tỉnh ven biển nhạy mặn**:
- **Bến Tre 2020:** thực tế `0,04` vs dự đoán `5,09` → phần dư **`-5,05 tấn/ha`**
- **Bến Tre 2016:** thực tế `0,05` vs dự đoán `4,76` → phần dư **`-4,71 tấn/ha`**
- **Cà Mau 2017:** thực tế `3,00` vs dự đoán `6,12` → phần dư **`-3,12 tấn/ha`**
- **Trà Vinh 2020:** thực tế `3,54` vs dự đoán `6,52` → phần dư **`-2,98 tấn/ha`**
- **Trà Vinh 2016:** thực tế `4,03` vs dự đoán `6,15` → phần dư **`-2,12 tấn/ha`**

- **Nghịch lý mưa Bến Tre (2015 vs 2020) — Bằng chứng định lượng biến bỏ sót (OVB):** So sánh cùng tỉnh **Bến Tre**, năm **2020** có chỉ số ENSO (`ONI = +0,72`) và độ khô khí quyển (`VPD = 0,801 kPa`) gần y hệt năm **2015** (`ONI = +0,70`, `VPD = 0,813 kPa`), thậm chí **lượng mưa 90 ngày tiền vụ tại tỉnh năm 2020 còn nhiều hơn năm 2015 tới `+44%` (`717,4 mm` vs `497,9 mm`)**. Thế nhưng năng suất 2015 đạt `5,09 tấn/ha`, còn 2020 mất trắng `0,04 tấn/ha`! Điều này chứng minh bằng toán học rằng mất mùa ven biển là cú sốc thủy văn **xâm nhập mặn từ lưu lượng dòng chảy thượng nguồn sông Mê Kông** (biến bỏ sót OVB) chứ không thể dự báo chỉ bằng mưa tại chỗ.
- **Dịch chuyển chế độ thích ứng (El Niño 2016 vs El Niño 2024):** So sánh trực tiếp hai đợt El Niño mạnh (`2016: ONI +2,45` vs `2024: ONI +1,90`), **`12/12` tỉnh có số liệu 2016 đều tăng năng suất Đông Xuân 2024** (`Bến Tre +5,04`, `Trà Vinh +2,66`, `Kiên Giang +1,60`, `Bạc Liêu +0,99` tấn/ha). Đây là lý do tại sao trên tập Test `2023–2024`, mô hình thuần cấu trúc `Structural_FE_Plus_Trend` (`0,1335` Tuyến B; `0,1754` Tuyến A) cạnh tranh sát sao với mô hình khí tượng `Ridge/Huber+Trend` (`0,1369–0,1447` Tuyến B): một giả thuyết bối cảnh hợp lý (nhất quán với báo cáo của Bộ NN&PTNT) là hiệu quả từ việc đẩy sớm lịch xuống giống né mặn và vận hành cống ngăn mặn tốt hơn giai đoạn 2016; tuy nhiên, vì bộ dữ liệu không có chuỗi ngày gieo thực tế và độ mặn đo trực tiếp, đây là diễn giải bối cảnh chứ chưa phải kết luận nhân quả từ mô hình.

![Hình 05: Bản đồ phần dư LOYO 10 năm & Nghịch lý mưa Bến Tre](../results/figures/05_residual_attribution_salinity_13provinces.png)

## 8.2. Phân tích Độ nhạy Siêu tham số $\alpha$, Khung lịch & Ngoại kiểm OOD (Hình `08`, `04`, `06`)
1. **Độ nhạy siêu tham số điều chuẩn $\alpha$ (`results/metrics/hyperparameter_alpha_sensitivity.csv`, Hình `08`):**
   - Với **Huber**, sai số Expanding-CV cực kỳ phẳng và ổn định trên cả dải rộng $\alpha \in [0{,}1; 100]$ (`CV MAE = 0,1782–0,1831`), chứng tỏ kết quả không phụ thuộc vào việc "tinh chỉnh ăn may" tại một điểm tham số duy nhất.
   - Với **Ridge (L2)**, vùng tối ưu mượt nằm trong $\alpha \in [2; 25]$ (`CV = 0,1881–0,1980`, `Test = 0,1324–0,1613`).
   - Với **Lasso (L1)**, vùng tốt nằm ở $\alpha \in [0{,}005; 0{,}02]$; khi tăng $\alpha > 0{,}1$, phạt L1 ép toàn bộ hệ số về `0` khiến sai số tăng vọt trở về ngang Baseline (`0,2636–0,2899`).
2. **Độ nhạy dịch khung lịch thời vụ (`±10/±15 ngày`) & Không gian (`Zonal` vs `1 điểm`, Hình `04`):**
   - *Thiết kế & Phạm vi:* Thực hiện trên **cùng `90` quan sát của 3 tỉnh Tuyến B** (`An Giang, Kiên Giang, Cần Thơ`), tạo `6` kịch bản đặc trưng (`540` dòng tổng hợp, không phải 540 quan sát năng suất độc lập): 5 mức dịch đều cả ngày đầu và ngày cuối `{-15, -10, 0, +10, +15}` ngày (giữ nguyên độ dài cửa sổ) + 1 kịch bản lấy khí tượng `1 điểm` tọa độ. Với mỗi kịch bản, quy trình tính lại đặc trưng khí tượng, chọn lại siêu tham số và huấn luyện lại mô hình.
   - *Độ nhạy đặc trưng khí tượng:* Các biến trung bình/tổng giữ tương quan cao với lịch gốc khi dịch `±10 ngày` (`t2m_mean_c`: `0,971–0,988`; `precip_total_mm`: `0,979–0,987` với chênh lệch tuyệt đối TB `58–66 mm`; `rh2m`: `0,960–0,970`; `t2m_max_mean_c`: `0,947–0,954`), trong khi biến đếm cực đoan `hot_days_gt35c` nhạy rõ hơn với biên ngày (`r = 0,916–0,935`, lệch TB `~5 ngày` ở `±10n`; `r = 0,831–0,880`, lệch TB `7,3–7,6 ngày` ở `±15n`).
   - *Kết quả mô hình (`results/metrics/track_b_sensitivity_model_results.csv`):* **`Ridge + Trend`** duy trì `Test MAE = 0,1369–0,1683 tấn/ha`, thấp hơn `Baseline_Median` (`0,3002`) ở cả 5 mức dịch lịch (tăng nhẹ từ `0,1369` ở lịch gốc lên `0,1683` ở `+15 ngày`). Cấu hình **`Huber` không xu hướng năm** giữ ưu thế trên **Expanding-CV** ở cả 5 mức lịch (`0,1855–0,1924 < Baseline CV 0,2624`), nhưng trên tập **Test** đạt `0,2953–0,3022` (cao hơn nhẹ so với `0,3002` tại `-15, -10, +15 ngày` do không chứa biến xu hướng năm). Tại lịch gốc, phép gán **Zonal GADM** đạt CV tốt hơn `1 điểm` (`0,1881` vs `0,1937` với `Ridge+Trend`).
   - *Ranh giới diễn giải:* Kết quả này cung cấp bằng chứng về độ nhạy của quy trình dự báo trước phép dịch đều cửa sổ trên 3 tỉnh Tuyến B, nhưng **chưa xác nhận lịch tham chiếu đúng với thực tế từng tỉnh–năm trên toàn 13 tỉnh** (chưa bao phủ trường hợp lệch lịch khác chiều giữa các năm/tỉnh hoặc thay đổi độ dài sinh trưởng).
3. **Ngoại kiểm địa lý ngoài mẫu (OOD 7 dòng & Chuyển giao 10 tỉnh, Hình `06`):**
   - Áp mô hình `Ridge` huấn luyện chỉ trên 3 tỉnh thượng nguồn sang `7` bản ghi độc lập tại `Tiền Giang`, `Vĩnh Long`, `Cà Mau` giúp **giảm `23,6%` sai số** (`MAE 0,1884 → 0,1440`), riêng tại `Cà Mau` mô hình dự báo cao hơn thực tế (`+0,307 tấn/ha`) đúng theo kỳ vọng chênh lệch sinh thái ven biển.
   - Kiểm định chuyển giao hệ số khí tượng từ 3 tỉnh thượng nguồn sang 10 tỉnh còn lại trong vụ ĐX 2023–2024 cho `MAE = 0,4596` (tốt hơn huấn luyện thô toàn vùng `0,5104`, nhưng kém hơn trung vị từng tỉnh `0,2845`), xác nhận tính **dị biệt không gian (spatial heterogeneity)** giữa vùng phù sa ngọt và vùng ven biển ĐBSCL.

![Hình 08: Độ nhạy siêu tham số alpha của Ridge, Huber & Lasso](../results/figures/08_hyperparameter_alpha_sensitivity.png)

![Hình 04: Độ nhạy khung lịch thời vụ và không gian](../results/figures/04_sensitivity_calendar_and_spatial.png)

![Hình 06: Ngoại kiểm địa lý OOD và chuyển giao không gian](../results/figures/06_spatial_generalization_ood_check.png)

## 8.3. Diễn giải hệ số mô hình, Hạn chế & So sánh với nghiên cứu liên quan
- **Diễn giải định lượng hệ số chuẩn hóa (`results/metrics/regularization_ols_ridge_lasso_huber_coefs.csv`, Tuyến B dev):**
  - `year_z` (xu hướng công nghệ & thủy lợi): **`+0,1248`** (Huber) / **`+0,1326`** (Lasso) / **`+0,0928`** (Ridge) — là động lực tăng năng suất lớn nhất và ổn định nhất trên cả 3 vụ.
  - `ws2m_mean_ms` (tốc độ gió 2m): **`-0,0502`** (Huber) / **`-0,0428`** (Ridge) / **`-0,0190`** (Lasso) — gió mạnh liên hệ âm nhất quán với năng suất (đổ ngã lúa, đặc biệt vụ Thu Đông).
  - `oni_pre_season` (ENSO tiền vụ): **`-0,0645`** (Huber) / **`-0,0353`** (Ridge) — pha El Niño dương liên hệ âm với độ lệch năng suất trong giai đoạn `2015–2022`.
  - `precip_total_mm` (`+0,0165`) và `pre_season_rain_90d_mm` (`+0,0103`) mang dấu dương hợp lý với nông học, trong khi `Lasso (α = 0,03)` co 4 biến yếu về `0` chỉ giữ `year_z` và `ws2m`.
- **Đối chiếu với tài liệu & nghiên cứu liên quan về lúa ĐBSCL:**
  - Về **cấu trúc phân bậc năng suất 3 vụ (`Đông Xuân > Hè Thu > Thu Đông`)** và khung lịch thời vụ phân vùng sinh thái: kết quả hoàn toàn nhất quán với bản đồ lịch lúa **RiceAtlas (Laborte et al., 2017)** và báo cáo tổng kết sản xuất lúa của **Cục Trồng trọt — Bộ NN&PTNT**.
  - Về **tác động kép của El Niño và xâm nhập mặn lưu vực Mê Kông**: phát hiện phần dư LOYO cực âm tại Bến Tre và Trà Vinh năm `2016, 2020` và sự phục hồi mạnh năm `2024` khớp chặt với các đánh giá chính thức của Bộ NN&PTNT về hiệu quả chuyển đổi lịch xuống giống sớm Đông Xuân và hệ thống cống kiểm soát mặn (Cái Lớn – Cái Bé, Ninh Quới, cống đập Ba Lai) giúp giảm thiệt hại trên `90%` ở mùa khô 2023–2024 so với 2015–2016.
  - Về **lựa chọn mô hình hồi quy trên cỡ mẫu bảng nhỏ**: ưu thế của `Huber/Ridge/Lasso` so với `OLS` (khi vi phạm chuẩn hóa đuôi nặng) và so với `SVR-RBF/RF/MLP` (dễ overfit hoặc khó ngoại suy xu hướng) phù hợp chặt chẽ với nguyên lý đánh đổi độ chệch – phương sai (*Bias–Variance Tradeoff*) trong **Hastie, Tibshirani & Friedman (2009)** và **Huber (1964)**.
- **Hạn chế & Rủi ro còn tồn tại:** Cỡ mẫu cấp tỉnh còn nhỏ (`n = 90` Tuyến B; `n = 127/130` Tuyến A); chưa thu thập được chuỗi ngày gieo–thu hoạch thực tế đầy đủ cho từng tỉnh–năm giai đoạn `2015–2024` (đang dùng khung tham chiếu cố định theo 3 tiểu vùng do nhóm xây dựng); chưa có dữ liệu độ mặn thực địa `g/l` và lưu lượng đầu nguồn Mê Kông; dữ liệu 2024 là ước tính sơ bộ; phân tích hồi cứu dùng khí tượng tổng hợp cả vụ chưa phải mô hình dự báo sớm trước thu hoạch (*in-season early warning*).

---

# 9. ỨNG DỤNG — DASHBOARD TƯƠNG TÁC OFFLINE (`dashboard/index.html`)

Để phục vụ trực quan hóa kết quả và minh họa sống động trong buổi bảo vệ mà không phụ thuộc kết nối Internet, nhóm xây dựng ứng dụng **Dashboard Hồi quy offline (`scripts/build_dashboard.py` → `dashboard/index.html`)** gồm **4 tab thuần Hồi quy**:
1. **Tab 1 — Khám phá 13 Tỉnh, 3 Vụ & Nghịch lý Simpson:** Chọn từng tỉnh trong 13 tỉnh ĐBSCL, chuyển đổi Tuyến A / Tuyến B, xem KPI ngoại lệ $3\sigma$, đồ thị diễn biến 10 năm có đánh dấu vùng `Test khóa kín`, và **nút bấm đối chiếu trực tiếp Nghịch lý Simpson** (`Tương quan thô` ↔ `Tương quan thực sau khử Tỉnh×Vụ` đảo dấu `8/8` biến).
2. **Tab 2 — So sánh Đa phương pháp Hồi quy, Kiểm định OLS & Độ nhạy $\alpha$:** Lọc cả 4 bộ thử nghiệm (`Tuyến B 21 mô hình`, `Tuyến A ĐX 127 / 125`, `Tuyến A HT–TĐ 130`), biểu đồ thanh CV vs Test, bảng kiểm định OLS `GĐ1–GĐ4`, đồ thị độ nhạy $\alpha$ (`Ridge` & `Huber`), và bảng đầy đủ `MAE, MSE, RMSE, MAPE, R², Thời gian (ms), Độ phức tạp, Khả năng giải thích`.
3. **Tab 3 — Mô phỏng Hồi quy What-If (Trọng số thật Huber & Ridge):** Dùng đúng trọng số tối ưu từ Expanding-CV (`Huber α=10, ε=1,5` đối chiếu `Ridge α=5` cho Tuyến B; `Huber α=50` cho Tuyến A 13 tỉnh), cho phép kéo thanh trượt 5 biến khí tượng + năm hoặc bấm 4 kịch bản mẫu (*Trung vị lịch sử*, *La Niña*, *El Niño 2016*, *Gió bão*), hiển thị ngay năng suất dự báo, phân rã đóng góp tuyến tính $\beta_j z_j$ và cảnh báo OVB mặn ven biển.
4. **Tab 4 — Thư viện 8 Biểu đồ Hồi quy 300 DPI:** Xem và phóng to toàn màn hình đủ 8 biểu đồ khoa học của báo cáo.

---

# 10. KẾT LUẬN & HƯỚNG PHÁT TRIỂN

## 10.1. Kết luận (Trả lời trực tiếp 4 câu hỏi nghiên cứu)
- **Trả lời RQ1:** Sau khi loại trừ hiệu ứng cố định `Tỉnh × Vụ`, **Nghịch lý Simpson** được làm sáng tỏ (`8/8` biến khí tượng đảo dấu hoàn toàn), và mỗi mùa vụ có nút thắt khí tượng khác biệt: Đông Xuân nhạy với mưa 90 ngày tiền vụ (`+0,41`) và ENSO (`-0,20`); Hè Thu nhạy với nắng nóng–khô hạn (`Mưa +0,54`, `Ngày khô -0,51`, `VPD -0,42`); Thu Đông nhạy nhất với tốc độ gió 2m (`-0,61`) và tăng trưởng kỹ thuật nhanh nhất (`+0,078 tấn/ha/năm`).
- **Trả lời RQ2:** Trong bài toán Hồi quy trên dữ liệu bảng cấp tỉnh cỡ mẫu nhỏ có ngoại lệ thiên tai, **Hồi quy tuyến tính bền vững & điều chuẩn (`Huber`, `Ridge`, `Lasso`)** trên 5 đặc trưng vật lý trực giao + xu hướng năm là phương án tối ưu nhất — vượt trội `Mean Predictor` (`-72,5%` CV MAE), `Baseline_Median` (`-32,5%` CV, `-52% → -54%` Test MAE), `OLS` thuần (hỏng khi có thiên tai mặn) và các mô hình phi tuyến phức tạp (`RF`, `GBR`, `SVR-RBF`, `MLP-ReLU`), đồng thời chạy nhanh (`< 200 ms`) và minh bạch từng hệ số.
- **Trả lời RQ3:** `5/5` sai số âm lớn nhất toàn vùng ĐBSCL nằm tại các tỉnh ven biển trong năm hạn mặn lịch sử (`Bến Tre 2016/2020`, `Cà Mau 2017`, `Trà Vinh 2016/2020`). Nghịch lý mưa Bến Tre `2015 vs 2020` chứng minh nguyên nhân cốt lõi là biến bỏ sót **xâm nhập mặn thượng nguồn Mê Kông (OVB)**, trong khi dữ liệu `2024` ghi nhận rõ **dịch chuyển chế độ thích ứng** (`12/12` tỉnh tăng năng suất ĐX so với El Niño 2016).
- **Trả lời RQ4:** Trên dải tham số rộng $\alpha \in [2; 25]$ (Ridge) và $[0{,}1; 100]$ (Huber), sai số CV duy trì ổn định. Trong 5 mức dịch đều cửa sổ lịch `±10/±15 ngày` trên 90 quan sát của 3 tỉnh Tuyến B, `Ridge + Trend` giữ `Test MAE = 0,1369–0,1683 < Baseline 0,3002` và `Huber` (không xu hướng) giữ ưu thế trên CV (`0,1855–0,1924 < 0,2624`), phép gán `Zonal` tốt hơn `1 điểm` tại lịch gốc, và ngoại kiểm địa lý OOD 7 dòng giảm `23,6%` sai số; tuy nhiên khung lịch cố định vẫn là một giới hạn cần đối chiếu thêm với tiến độ gieo–gặt thực địa từng tỉnh–năm.

## 10.2. Hướng phát triển
1. **Tích hợp biến thủy văn – xâm nhập mặn thực địa:** Bổ sung độ mặn tối đa (`g/l`) tại các trạm cửa sông (Sơn Đốc, An Thuận, Trần Đề, Sông Đốc) và lưu lượng sông Mê Kông tại Tân Châu – Châu Đốc để khắc phục hoàn toàn OVB vùng ven biển.
2. **Nâng độ phân giải không gian xuống cấp huyện & ảnh vệ tinh viễn thám:** Kết hợp chỉ số thực vật `NDVI/EVI` (Sentinel-2 / MODIS) và cơ cấu giống lúa nhằm tăng cỡ mẫu $n$ lên hàng trăm–nghìn quan sát, mở đường kiểm chứng lại các mô hình phi tuyến.
3. **Mở rộng sang bài toán dự báo sớm trong vụ (*In-Season Forecasting*):** Dùng khí tượng nửa đầu vụ (30–60 ngày sau sạ) kết hợp dự báo ENSO đa tháng để hỗ trợ cảnh báo sớm trước thời điểm thu hoạch.
4. **Cập nhật số liệu chính thức 2024–2025:** Hiệu chỉnh chuỗi số liệu khi Cục Thống kê ban hành Niên giám Thống kê chính thức kỳ kế tiếp.

---

# 11. TÀI LIỆU THAM KHẢO (CHUẨN APA 7TH)

1. Cục Thống kê Việt Nam (NSO / GSO). (2016–2025). *Niên giám Thống kê Việt Nam các năm 2015–2024 (Mục Nông, Lâm nghiệp và Thủy sản — Diện tích, Năng suất, Sản lượng lúa theo mùa vụ và tỉnh/thành phố)*. Nhà xuất bản Thống kê. https://www.gso.gov.vn
2. Cục Thống kê tỉnh An Giang, Cục Thống kê tỉnh Kiên Giang, & Cục Thống kê thành phố Cần Thơ. (2016–2025). *Niên giám Thống kê cấp tỉnh giai đoạn 2015–2024 (Số liệu tách riêng vụ Đông Xuân, Hè Thu, Thu Đông)*.
3. GADM. (2022). *Database of Global Administrative Areas (Version 4.1) — Vietnam Level 1 Administrative Boundaries*. https://gadm.org
4. Han, J., Kamber, M., & Pei, J. (2012). *Data mining: Concepts and techniques* (3rd ed.). Morgan Kaufmann.
5. Hand, D. J., Mannila, H., & Smyth, P. (2001). *Principles of data mining*. MIT Press.
6. Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning: Data mining, inference, and prediction* (2nd ed.). Springer. https://doi.org/10.1007/978-0-387-84858-7
7. Huber, P. J. (1964). Robust estimation of a location parameter. *The Annals of Mathematical Statistics*, 35(1), 73–101. https://doi.org/10.1214/aoms/1177703732
8. Laborte, A. G., Gutierrez, M. A., Balanza, J. G., Saito, K., Zwart, S. J., Boschetti, M., Murty, M. V. R., Villano, L., Aunario, J. K., Reinke, R., Koo, J., Hijmans, R. J., & Nelson, A. (2017). RiceAtlas, a spatial database of global rice calendars and production. *Scientific Data*, 4, 170074. https://doi.org/10.1038/sdata.2017.74
9. NASA Langley Research Center. (2024). *Prediction of Worldwide Energy Resources (POWER) Agroclimatology Daily Data (MERRA-2 Reanalysis)*. National Aeronautics and Space Administration. https://power.larc.nasa.gov
10. NOAA Physical Sciences Laboratory (PSL). (2024). *Oceanic Niño Index (ONI — 3-Month Running Mean of ERSST.v5 SST Anomalies in the Niño 3.4 Region)*. National Oceanic and Atmospheric Administration. https://psl.noaa.gov/data/correlation/oni.data
11. Phan Thành Huấn. (2024). *Bài giảng học phần Phân tích dữ liệu & Hướng dẫn thực hiện Đồ án môn học*. Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn.

---

# 12. PHỤ LỤC (MÃ NGUỒN, BẢNG CHI TIẾT, AI USE LOG & CONTRIBUTION LOG)

## 12.1. Hướng dẫn tái lập toàn bộ kết quả 100% offline (3 bước)
Môi trường đã kiểm chứng: `Node.js 18+`, `Python 3.10.9` (`requirements.txt`: `numpy==2.2.5`, `pandas==2.2.3`, `scipy==1.15.3`, `scikit-learn==1.7.2`, `matplotlib==3.10.3`, `seaborn==0.13.2`, `pillow`).

```powershell
# Bước 1: Tái tạo & kiểm định cổng chất lượng 5 bảng dữ liệu sạch (PASS gate)
powershell -ExecutionPolicy Bypass -File scripts/run_cleaning_pipeline.ps1

# Bước 2: Chạy toàn bộ pipeline thuần Hồi quy (EDA, 3σ, VIF, OLS GĐ1-GĐ4,
#         21 mô hình Tuyến B, 15 mô hình Tuyến A, Độ nhạy α/Lịch, LOYO, OOD & 8 Biểu đồ)
python scripts/run_eda_and_modeling.py

# Bước 3: Tái tạo Dashboard tương tác offline 4 tab (dashboard/index.html)
python scripts/build_dashboard.py
```

## 12.2. Danh mục tệp kết quả (`results/metrics/` & `results/figures/`)
- **16 bảng kết quả (`results/metrics/`):** `eda_descriptive_summary.csv`, `eda_3sigma_outliers_audit.csv`, `eda_vif_comparison.csv`, `eda_within_correlations.csv`, `eda_simpson_paradox_summary.csv`, `ols_full_coefficients_table.csv`, `ols_assumptions_diagnostics_gd1_to_gd4.csv`, `feature_selection_stepwise_comparison.csv`, `regularization_ols_ridge_lasso_huber_coefs.csv`, `track_b_3seasons_model_comparison.csv`, `track_b_3seasons_test_predictions.csv`, `track_b_test_error_breakdown.csv`, `track_a_delta13_model_comparison.csv`, `track_a_dx_test_predictions.csv`, `track_a_dx_loyo_residuals_attribution.csv`, `hyperparameter_alpha_sensitivity.csv`, `track_b_sensitivity_model_results.csv`, `external_ood_7rows_predictions.csv`, `spatial_heterogeneity_transfer_test.csv`, `master_analysis_summary.json`.
- **8 biểu đồ 300 DPI (`results/figures/`):** `01_eda_yield_by_season_and_province.png` → `08_hyperparameter_alpha_sensitivity.png`.

## 12.3. Phụ lục bắt buộc: Data Card, AI Use Log & Contribution Log
- **Data Card đầy đủ (Nguồn, Giấy phép, Hạn chế, Đạo đức & Quyền riêng tư):** xem tại [DATA_CARD.md](DATA_CARD.md).
- **Nhật ký sử dụng AI (`AI Use Log`), Danh sách 3 thí nghiệm tự thiết kế & Bảng phân công đóng góp (`Contribution Log` 50% / 50%):** xem đầy đủ tại [AI_USE_AND_CONTRIBUTION_LOG.md](AI_USE_AND_CONTRIBUTION_LOG.md).
