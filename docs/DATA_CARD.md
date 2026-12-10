# DATA CARD — Bộ dữ liệu Khí tượng và Năng suất Lúa Đồng bằng sông Cửu Long (2015–2024)

> **Đồ án môn học:** Phân tích dữ liệu — Khoa CNTT, Trường Đại học Sài Gòn (**CBGD: Phan Thành Huấn**)  
> **Nhóm thực hiện:** Lê Thị Ngọc Giàu (`3123410088`) · Trần Ngọc An (`3123410004`)  
> **Cập nhật lần cuối:** Tháng 12/2026 · **Phiên bản dữ liệu:** `v2.0 (Pure-Regression Ready — Verified PASS)`

---

## 1. Thông tin tổng quan (Dataset Overview)

| Thuộc tính | Chi tiết |
|---|---|
| **Tên bộ dữ liệu** | Mekong Delta Rice Yield & Agro-Meteorological Panel Dataset (2015–2024) |
| **Bài toán mục tiêu** | **Hồi quy (Regression)** có cấu trúc bảng theo thời gian — dự báo và phân tích định lượng liên hệ giữa các yếu tố khí tượng theo mùa vụ với năng suất lúa (`yield_t_ha`, tấn/ha) |
| **Phạm vi không gian** | Toàn vùng **13/13 tỉnh/thành Đồng bằng sông Cửu Long** (theo địa giới hành chính trước năm 2025): An Giang, Bạc Liêu, Bến Tre, Cà Mau, Cần Thơ, Đồng Tháp, Hậu Giang, Kiên Giang, Long An, Sóc Trăng, Tiền Giang, Trà Vinh, Vĩnh Long |
| **Phạm vi thời gian** | **10 năm thu hoạch liên tiếp (`2015–2024`)**; chuỗi khí tượng ngày nền từ `01/01/2014` đến `31/12/2024` (để cắt cửa sổ vắt năm dương lịch cho vụ Đông Xuân 2015 và lượng mưa 90 ngày tiền vụ) |
| **Đơn vị quan sát** | `1 dòng = 1 Tỉnh × 1 Năm thu hoạch × 1 Mùa vụ` |
| **Tệp dữ liệu sạch chính thức** | `data/processed/tier1_core_3seasons_model_ready.csv` (**90 dòng**, Tuyến B — 3 vụ tách riêng) · `data/processed/tier2_delta13_dong_xuan_model_ready.csv` (**127 dòng**, Tuyến A ĐX 13 tỉnh) · `data/processed/tier2_delta13_combined_ht_td_model_ready.csv` (**130 dòng**, Tuyến A cụm HT–TĐ 13 tỉnh) · `data/processed/external_ood_7rows_supplemental.csv` (**7 dòng** ngoại kiểm địa lý) · `data/processed/tier1_sensitivity_calendar_and_spatial.csv` (**540 dòng** kiểm định độ nhạy) |
| **Tỷ lệ thiếu (Missing)** | **`0%`** trên tất cả 5 bảng đầu ra (`docs/cleaning_verification_report.json`: `cleaning_verification_passed = true`) |

---

## 2. Nguồn gốc dữ liệu & Giấy phép sử dụng (Provenance & Licensing)

Toàn bộ dữ liệu gốc được lưu bất biến trong `data/raw/` kèm bảng kiểm kê mã băm SHA-256 (`data/raw/raw_inventory.json`) và nhật ký đối soát (`data/interim/rice_reconciliation_log.csv`).

| # | Nguồn dữ liệu | Tổ chức phát hành | Nội dung trích xuất | Giấy phép / Truy cập |
|---|---|---|---|---|
| 1 | **Niên giám Thống kê (NGTK) Quốc gia (2015–2024)** | Cục Thống kê Việt Nam (NSO / GSO) | Diện tích (`nghìn ha`), Năng suất (`tạ/ha`), Sản lượng (`nghìn tấn`) lúa Đông Xuân và cụm Hè Thu–Thu Đông toàn 13 tỉnh ĐBSCL (đã nâng cấp số liệu 2019 từ sơ bộ sang chính thức theo NGTK 2021) | Dữ liệu thống kê công khai của cơ quan nhà nước Việt Nam (phục vụ nghiên cứu & học thuật) |
| 2 | **Niên giám Thống kê cấp Tỉnh (`An Giang`, `Kiên Giang`, `Cần Thơ`) & báo cáo Sở NN&PTNT** | Cục Thống kê các tỉnh ĐBSCL / Cục Trồng trọt | Số liệu tách riêng **3 mùa vụ** (`Đông Xuân`, `Hè Thu`, `Thu Đông`) cho Tuyến B (`90` dòng, chiếm `40,5%` sản lượng lúa toàn vùng) và `7` dòng ngoại kiểm OOD (`Tiền Giang`, `Vĩnh Long`, `Cà Mau`) | Công khai học thuật / cơ quan thống kê địa phương |
| 3 | **NASA POWER Daily Agroclimatology (MERRA-2 Reanalysis)** | NASA Langley Research Center | Chuỗi khí tượng ngày (`0,5° × 0,625°`, `21` ô lưới đất liền phủ ĐBSCL, giờ địa phương `LST`, 2014–2024): `T2M`, `T2M_MAX`, `T2M_MIN`, `PRECTOTCORR`, `RH2M`, `WS2M` | Public Domain / Open Data (NASA Earth Science Data) |
| 4 | **GADM v4.1 Administrative Boundaries** | GADM Database | Ranh giới hành chính cấp tỉnh Việt Nam dùng tính **trung bình trọng số diện tích giao cắt (`area-weighted zonal mean`)** cho từng tỉnh thay vì chỉ lấy 1 điểm tọa độ trung tâm | Miễn phí cho mục đích học thuật & phi thương mại |
| 5 | **NOAA PSL Oceanic Niño Index (ONI v5)** | NOAA Physical Sciences Laboratory | Chỉ số dị thường nhiệt độ mặt biển vùng Niño 3.4 trung bình trượt 3 tháng (`oni_pre_season`) làm tín hiệu ENSO quy mô lưu vực | Public Domain (U.S. Government / NOAA) |
| 6 | **Khung lịch thời vụ tham chiếu theo 3 tiểu vùng (do nhóm xây dựng)** | Tổng hợp từ 17 bản ghi trích xuất từ 9 nguồn (Cục Trồng trọt, Khuyến nông Quốc gia, địa phương & tham khảo RiceAtlas) | Khung ngày bắt đầu – kết thúc do nhóm chọn (`107–124 ngày` cho vụ đơn; `190–215 ngày` cho cụm HT–TĐ; tham chiếu chu kỳ `100–105 ngày` của giống BL9) dùng cắt khí tượng và tạo `6` kịch bản đặc trưng (`540 dòng = 6 × 90 quan sát` của 3 tỉnh Tuyến B) | Nguồn tham khảo công khai; mốc ngày cụ thể là giả định nghiên cứu của nhóm (nhãn nội bộ `B_official_subregional_framework`) |

---

## 3. Cấu trúc 2 tuyến dữ liệu song hành & Mô tả đặc trưng chính

| Nhóm biến | Biến số chính | Vai trò trong mô hình Hồi quy | Ghi chú kỹ thuật |
|---|---|---|---|
| **Biến mục tiêu (Target)** | `yield_t_ha` (tấn/ha) | **Đầu ra $y$** cần dự báo | Quy đổi `tạ/ha ÷ 10`; kiểm toán công thức `Sản lượng ≈ Diện tích × Năng suất` (`100%` đạt biên làm tròn nguồn) |
| **Biến bị cấm (Anti-Leakage)** | `area_ha`, `production_t` | **Chỉ dùng EDA mô tả — TUYỆT ĐỐI KHÔNG làm đầu vào $X$** | Tránh rò rỉ toán học trực tiếp ($y = \text{Prod}/\text{Area}$) |
| **Khóa thời gian & cấu trúc** | `province_id`, `season`, `ecological_subregion`, `harvest_year`, `time_split` | Khử hiệu ứng cố định (`Province × Season`) & xu hướng công nghệ (`year_z`); chia tập `train/val/test` | Chia nghiêm ngặt theo trục thời gian (`train 2015–2020`, `val 2021–2022`, `test 2023–2024`), **không shuffle** |
| **5 đặc trưng khí tượng trực giao** | `vpd_mean_kpa`, `precip_total_mm`, `ws2m_mean_ms`, `pre_season_rain_90d_mm`, `oni_pre_season` | **Đầu vào chính $X$** của hệ mô hình hồi quy | Rút gọn từ `14` biến thô nhằm giải quyết đa cộng tuyến (`VIF max` giảm từ `53,47` xuống `2,72`) |
| **9 đặc trưng khí tượng mở rộng** | `t2m_mean_c`, `t2m_max_mean_c`, `t2m_max_peak_c`, `t2m_min_mean_c`, `rh2m_mean_pct`, `hot_days_gt35c`, `dry_days_lt1mm`, `max_consecutive_dry_days`, `heavy_rain_days_gt20mm` | Dùng trong EDA, chứng minh Nghịch lý Simpson, kiểm định Stepwise/Forward/Backward | Không đưa đồng thời toàn bộ vào OLS vì `VIF > 10` |
| **Cờ kiểm toán nghiệp vụ** | `domain_outlier_flag`, `revision_status`, `source_sha256` | Gắn nhãn thiên tai hạn mặn (`Bến Tre 2016/2020`) và truy xuất nguồn gốc | Bảo toàn ngoại lệ thật, đánh giá song song **Dual-Regime (`127` vs `125`)** |

Chi tiết toàn bộ 42 cột dữ liệu (43 cột ở tệp kiểm định độ nhạy) xem tại [DATA_DICTIONARY.md](DATA_DICTIONARY.md) và 6 quyết định làm sạch tại [QUYET_DINH_LAM_SACH.md](QUYET_DINH_LAM_SACH.md).

---

## 4. Chất lượng dữ liệu, Điểm yếu & Hạn chế đã biết (Quality & Known Limitations)

1. **Khuyết 3 dòng thật ở Tuyến A ĐX (`127/130`):** Cà Mau để trống số liệu lúa Đông Xuân trong 3 năm (`2015, 2016, 2018`) tại nguồn NSO (đã đối chiếu trực tiếp trang PDF `525/527/529`, xem [BANG_THO_DA_TRICH.md](BANG_THO_DA_TRICH.md); năm `2020` có số liệu `5,78 tấn/ha`); nhóm **không điền 0 và không nội suy giả mạo** 3 dòng này.
2. **Ngoại lệ thiên tai cực đoan (`3σ`):** `Bến Tre ĐX 2016` (`0,05 tấn/ha`, `z = -5,49`) và `Bến Tre ĐX 2020` (`0,04 tấn/ha`, `z = -5,50`) cùng `Cà Mau ĐX 2017` (`3,00 tấn/ha`, `z = -3,03`) là sự kiện xâm nhập mặn lịch sử có thật — được giữ nguyên kèm cờ `domain_outlier_flag` và kiểm soát bằng **Huber Loss** + **Dual-Regime**.
3. **Số liệu năm `2024` sơ bộ (`preliminary`):** Theo thông lệ công bố của Cục Thống kê, số liệu năm gần nhất (2024) là ước tính/sơ bộ và có thể được điều chỉnh nhẹ ở kỳ NGTK kế tiếp.
4. **Biến bỏ sót ngoài phạm vi khí tượng (Omitted Variable Bias — OVB):** Dữ liệu hiện tại **chưa bao gồm** bức xạ mặt trời / số giờ nắng (chưa có đồng bộ trên cả 30 ô lưới MERRA-2), độ mặn đo trực tiếp tại trạm thủy văn (`g/l`), lưu lượng dòng chảy sông Mê Kông đầu nguồn (Tân Châu – Châu Đốc), cơ cấu giống lúa, phân bón và tiến độ vận hành cống ngăn mặn.
5. **Bản chất hồi cứu & Cỡ mẫu bảng cấp tỉnh:** Vì đặc trưng khí tượng tổng hợp theo toàn bộ cửa sổ mùa vụ và đơn vị là cấp tỉnh (`n = 90` ở Tuyến B; `n = 127/130` ở Tuyến A), mọi hệ số mô hình chỉ phản ánh **mối liên hệ quan sát (reduced-form association)**, không kết luận nhân quả tuyệt đối và không đại diện cho từng ruộng đơn lẻ.
6. **Giả định khung lịch thời vụ cố định theo tiểu vùng:** Nhóm chưa thu thập được chuỗi ngày gieo – thu hoạch thực tế đầy đủ cho từng tỉnh, từng năm trong giai đoạn `2015–2024`. Các mốc `window_start_date` và `window_end_date` là lựa chọn cố định theo tiểu vùng của nhóm từ các tài liệu tham khảo; thí nghiệm dịch lịch `±10/±15 ngày` chỉ kiểm tra độ nhạy của quy trình tái tạo đặc trưng và huấn luyện lại trên `90` quan sát của 3 tỉnh Tuyến B khi dịch đều hai đầu cửa sổ, chưa xác nhận lịch gốc khớp với thực tế từng tỉnh–năm trên toàn vùng 13 tỉnh.

---

## 5. Rủi ro Đạo đức, Quyền riêng tư & Sử dụng có trách nhiệm (Ethics & Privacy)

- **Quyền riêng tư (Zero PII):** Toàn bộ bộ dữ liệu chỉ chứa thống kê nông nghiệp tổng hợp cấp tỉnh và dữ liệu khí tượng vệ tinh/tái phân tích lưới rộng. **Không chứa bất kỳ thông tin định danh cá nhân (PII)** nào của nông hộ, cá nhân hay tổ chức tư nhân; không phát sinh rủi ro xâm phạm dữ liệu cá nhân.
- **Minh bạch và trung thực dữ liệu:** Mọi bước gộp nguồn, quy đổi đơn vị và nâng cấp số liệu 2019 đều được lưu dấu vết tự động bằng mã băm `SHA-256` và nhật ký `rice_reconciliation_log.csv`. Tuyệt đối không xóa bỏ dữ liệu bất lợi để làm đẹp chỉ số $R^2$/MAE.
- **Rủi ro diễn giải sai & khuyến nghị sử dụng có trách nhiệm:**
  - *Cảnh báo ngụy biện sinh thái (Ecological Fallacy):* Không suy diễn trực tiếp kết quả cấp tỉnh xuống năng suất một hộ nông dân cụ thể.
  - *Cảnh báo phạm vi ứng dụng:* Dashboard mô phỏng What-If và hệ số hồi quy chỉ mang tính **hỗ trợ tham khảo học thuật & nhận diện xu hướng rủi ro khí hậu**, tuyệt đối **không thay thế** bản tin cảnh báo xâm nhập mặn của cơ quan khí tượng thủy văn hoặc khuyến cáo lịch xuống giống chính thức của Sở NN&PTNT.
  - *Không sử dụng cho mục đích đầu cơ hoặc định giá tín dụng/bảo hiểm nông nghiệp* khi chưa hiệu chuẩn thêm dữ liệu thủy văn – độ mặn thực địa và khảo sát vi mô.
