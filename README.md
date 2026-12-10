# Phân tích mối liên hệ giữa khí tượng và năng suất lúa ở Đồng bằng sông Cửu Long theo ba mùa vụ (2015–2024)

**Đồ án môn học Phân tích Dữ liệu — Khoa CNTT, Trường Đại học Sài Gòn (CBGD: Phan Thành Huấn)**  
**Sinh viên thực hiện:** Lê Thị Ngọc Giàu (`3123410088`) · Trần Ngọc An (`3123410004`)  
**Loại bài toán:** **Hồi quy (Regression)** trên dữ liệu bảng theo thời gian (`Past → Future`, không shuffle)

---

## 1. Phạm vi chính thức & Thiết kế dữ liệu
- **Phạm vi (`DeTaiPTDL.pdf`):** Toàn vùng **13/13 tỉnh ĐBSCL** theo địa giới trước 2025, giai đoạn **2015–2024**, tổ chức qua **2 tuyến phân tích song hành cùng thuộc phạm vi chính** (chi tiết xem [DATA_CARD.md](docs/DATA_CARD.md)):
  - **Tuyến A (Toàn vùng 13 tỉnh):** Đông Xuân (`127` dòng) và cụm Hè Thu–Thu Đông (`130` dòng), tổng `257` dòng từ NSO (đã nâng cấp số liệu 2019 chính thức) ghép khí tượng trọng số diện tích GADM v4.1 (21 ô lưới đất liền NASA POWER MERRA-2) và chỉ số ENSO (NOAA PSL ONI).
  - **Tuyến B (Tách riêng 3 mùa vụ):** `An Giang`, `Kiên Giang`, `Cần Thơ` (`90` dòng cân bằng `3 tỉnh × 10 năm × 3 vụ`, chiếm **40,5% sản lượng lúa toàn ĐBSCL**) + `7` bản ghi ngoại kiểm địa lý OOD (`Tiền Giang`, `Vĩnh Long`, `Cà Mau`) + `540` dòng kiểm định độ nhạy lịch thời vụ & không gian.
- **Chống rò rỉ dữ liệu (Anti-Leakage):** Chia tập theo thời gian tăng dần (`train 2015–2020`, `val 2021–2022` / `Expanding-Window CV 2019–2022`, khóa kín `test 2023–2024`); tuyệt đối không đưa `area_ha` và `production_t` vào đầu vào dự báo năng suất.

## 2. Cấu trúc thư mục dự án
```text
mekong-rice-yield-analysis/
├── DeTaiPTDL.pdf                                 # Phiếu đăng ký đề tài chính thức
├── requirements.txt                              # Danh sách phiên bản thư viện Python tái lập
├── data/
│   ├── raw/                                      # Dữ liệu gốc bất biến + SHA-256 catalog
│   ├── interim/                                  # Bảng trung gian, log đối soát & lịch thời vụ
│   └── processed/                                # 5 bảng sạch sẵn sàng Hồi quy & kiểm định độ nhạy
├── scripts/
│   ├── collect_all_raw.ps1                       # Thu thập dữ liệu gốc đa nguồn
│   ├── run_cleaning_pipeline.ps1                 # Pipeline làm sạch 5 bước & tự động verify PASS
│   ├── run_eda_and_modeling.py                   # Pipeline thuần Hồi quy: EDA, 3σ, VIF, OLS GĐ1–GĐ4,
│   │                                             # 21 mô hình Tuyến B, 15 mô hình Tuyến A, Độ nhạy α/Lịch,
│   │                                             # LOYO, OOD & 8 Biểu đồ 300 DPI (RANDOM_SEED = 42)
│   └── build_dashboard.py                        # Sinh Dashboard Hồi quy offline 4 tab từ trọng số thật
├── dashboard/
│   └── index.html                                # Dashboard tương tác 4 tab (chạy offline trên trình duyệt)
├── notebooks/
│   └── Mekong_Rice_Yield_Full_Analysis.ipynb     # Notebook thuần Hồi quy đã thực thi (có bảng HTML & 8 hình)
├── slide/
│   ├── SLIDE_BAO_CAO_DO_AN_SGU.html              # Bộ 12 slide chính (15 phút) + 3 slide phụ lục (đủ 8 biểu đồ)
│   └── BO_CAU_HOI_VA_PHAN_BIEN_VAN_DAP.md        # Sổ tay Q&A duy nhất (phản biện, học hiểu + link code, kịch bản 15' & ôn 7 ngày)
├── results/
│   ├── figures/                                  # 8 biểu đồ Hồi quy PNG 300 DPI (Hình 01–08)
│   └── metrics/                                  # 20 bảng kết quả CSV/JSON (MAE, MSE, RMSE, MAPE, R², Runtime)
└── docs/
    ├── DATA_CARD.md                              # Data Card chuẩn (nguồn, giấy phép, hạn chế, đạo đức & PII)
    ├── AI_USE_AND_CONTRIBUTION_LOG.md            # Nhật ký dùng AI, 3 thí nghiệm tự thiết kế & phân công 50/50
    ├── BAO_CAO_PHAN_TICH_VA_MO_HINH.md           # Báo cáo hoàn chỉnh theo đúng cấu trúc 12 mục (APA 7th)
    ├── DATA_DICTIONARY.md                        # Từ điển dữ liệu đầy đủ
    ├── QUYET_DINH_LAM_SACH.md                    # 6 quyết định nghiệp vụ – kỹ thuật làm sạch
    └── PHAN_BIEN_THU_THAP_VA_GHEP_NOI.md         # Phản biện logic thu thập & ghép nối đa nguồn
```

## 3. Hướng dẫn tái lập 100% (Offline, không cần mạng)
Môi trường đã kiểm chứng: `Node.js 18+` và `Python 3.10.9` (`numpy 2.2.5`, `pandas 2.2.3`, `scipy 1.15.3`, `scikit-learn 1.7.2`, `matplotlib 3.10.3`, `seaborn 0.13.2`, `RANDOM_SEED = 42`).

```powershell
# Bước 1: Tái tạo & kiểm định toàn bộ dữ liệu sạch (PASS gate)
powershell -ExecutionPolicy Bypass -File scripts/run_cleaning_pipeline.ps1

# Bước 2: Chạy toàn bộ pipeline thuần Hồi quy (EDA, 3σ, VIF, OLS GĐ1–GĐ4,
#         đa mô hình Tuyến B & Tuyến A, Độ nhạy α/Lịch, LOYO, OOD & 8 Biểu đồ 300 DPI)
python scripts/run_eda_and_modeling.py

# Bước 3: Tái tạo Dashboard tương tác offline 4 tab (dashboard/index.html)
python scripts/build_dashboard.py
```

## 4. Tóm tắt 4 phát hiện cốt lõi (Thuần Hồi quy)
1. **Nghịch lý Simpson & Đa cộng tuyến:** Trộn gộp 3 mùa vụ làm đảo dấu toàn bộ **`8/8` biến khí tượng** (`Tổng mưa`: $r_{\text{thô}} = -0{,}738 \to r_{\text{thực}} = +0{,}369, p = 0{,}0003$). Lọc 5 đặc trưng vật lý trực giao hạ **VIF cực đại từ `53,47` xuống `2,72`**, bóc tách nút thắt riêng của 3 vụ (Đông Xuân: mưa 90n tiền vụ `+0,41`; Hè Thu: nắng nóng/khô hạn `Mưa +0,54, Ngày khô -0,51`; Thu Đông: gió 2m `-0,61`).
2. **So sánh đa kỹ thuật Hồi quy (cùng giao thức `Past → Future`, đủ 5 độ đo `MAE/MSE/RMSE/MAPE/R²`):**
   - **Tuyến B (`n = 90`, 21 cấu hình):** **`Huber_Anomaly_Ortho5_Trend`** đứng đầu Expanding-CV (`MAE = 0,1771`, giảm `72,5%` so với `Mean Predictor` `0,6450` và `32,5%` so với `Baseline_Median` `0,2624`); trên Test `2023–2024`, **`Ridge/Lasso/Huber + Trend`** đạt `MAE = 0,1369–0,1447` (`MAPE = 2,17–2,25%`, $R^2 = 0{,}949–0{,}954$), vượt trội `OLS` thuần, `Decision Tree`, `Random Forest` (chậm hơn 3×), `GBR`, `SVR-RBF` (overfit `0,3372`) và `MLP-ReLU`.
   - **Tuyến A 13 tỉnh Đông Xuân (Dual-Regime `127` vs `125`):** Kiểm định $3\sigma$ & Shapiro-Wilk ($p < 10^{-10}$) chứng minh 2 năm mất trắng Bến Tre phá vỡ `OLS` (`CV = 0,7180`), trong khi **`Huber`** thắng tuyệt đối mọi kỹ thuật ở cả 2 chế độ (`CV = 0,4482` đủ 127; `0,3519` ex-salinity 125).
3. **Phân tích lỗi LOYO 10 năm & Chứng minh OVB Hạn mặn:** `5/5` sai số lớn nhất toàn vùng thuộc vùng ven biển (`Bến Tre 2020: -5,05`, `Bến Tre 2016: -4,71`, `Cà Mau 2017: -3,12`, `Trà Vinh 2020: -2,98`, `Trà Vinh 2016: -2,12`). Tại Bến Tre, năm 2020 có mưa tiền vụ nhiều hơn năm 2015 tới `+44%` nhưng năng suất vẫn sập từ `5,09 → 0,04 tấn/ha` — bằng chứng định lượng của cú sốc xâm nhập mặn thượng nguồn Mê Kông (OVB).
4. **Độ nhạy, Giới hạn lịch thời vụ & Dịch chuyển chế độ thích ứng:** Sai số CV của `Huber/Ridge` ổn định trên dải rộng $\alpha$; trong 5 mức dịch đều cửa sổ lịch `±10/±15 ngày` trên 90 quan sát của 3 tỉnh Tuyến B (`540 = 6 × 90`), `Ridge + Trend` duy trì `Test MAE = 0,1369–0,1683 < Baseline 0,3002` và `Huber` (không xu hướng) giữ ưu thế trên CV (`0,1855–0,1924 < 0,2624`), phép gán `Zonal` tốt hơn `1 điểm` tại lịch gốc (lưu ý khung lịch `107–124 ngày` là tham chiếu do nhóm xây dựng từ 17 bản ghi/9 nguồn, chưa thay thế ngày gieo–gặt thực tế từng tỉnh–năm); ngoại kiểm OOD 7 dòng giảm `23,6%` sai số (`0,1884 → 0,1440`); so sánh El Niño `2016 vs 2024` ghi nhận `12/12` tỉnh tăng năng suất ĐX (phù hợp với giả thuyết bối cảnh về đẩy sớm lịch xuống giống né mặn và vận hành cống ngăn mặn; bộ dữ liệu chưa có ngày gieo thực tế để kiểm chứng trực tiếp).

Chi tiết đầy đủ xem tại [BAO_CAO_PHAN_TICH_VA_MO_HINH.md](docs/BAO_CAO_PHAN_TICH_VA_MO_HINH.md), [DATA_CARD.md](docs/DATA_CARD.md) và [AI_USE_AND_CONTRIBUTION_LOG.md](docs/AI_USE_AND_CONTRIBUTION_LOG.md).
