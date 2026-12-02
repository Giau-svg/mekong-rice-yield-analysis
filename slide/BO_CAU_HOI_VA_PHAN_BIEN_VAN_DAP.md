# Bộ 16 Câu hỏi & Đáp án Phản biện Vấn đáp (Thuần Hồi quy — Logic & Nghiệp vụ)

> **Dùng cho buổi bảo vệ 45 phút (15' thuyết trình + 30' hỏi đáp)** — Học phần Phân tích dữ liệu, ĐH Sài Gòn (**CBGD: Phan Thành Huấn**)  
> **Nguyên tắc trả lời cho người không chuyên code:** Luôn trả lời theo công thức **3 bước**: *(1) Khẳng định trực diện → (2) Giải thích lý do nghiệp vụ/logic → (3) Chốt bằng 1–2 con số thật đã kiểm chứng*.

---

## NHÓM A — CÂU HỎI VỀ ĐỀ TÀI, DỮ LIỆU & DATA CARD (Phụ trách chính: Giàu)

### Câu 1: Vì sao đề tài chỉ làm 1 bài toán Hồi quy mà không làm thêm Phân lớp, Gom cụm hay Luật kết hợp?
- **Trả lời:** Theo yêu cầu của môn học, mỗi đồ án chọn **1 loại bài toán phù hợp nhất với mục tiêu** và **so sánh sâu nhiều kỹ thuật khác nhau trong cùng loại bài toán đó** trên cùng thước đo công bằng. Biến mục tiêu của đề tài là **năng suất lúa (`yield_t_ha`, tấn/ha)** — một biến số thực liên tục, nên bài toán chuẩn xác nhất là **Hồi quy (Regression)**. Thay vì làm dàn trải nhiều tác vụ rời rạc, nhóm đi thật sâu vào Hồi quy: so sánh **9 họ kỹ thuật (21 cấu hình Tuyến B, 15 cấu hình Tuyến A)** từ `Mean Predictor → Median → OLS → Ridge/Lasso/Huber → Tree/RF/GBR/SVR/MLP` với đầy đủ kiểm định giả định OLS, phân tích lỗi LOYO và 3 thí nghiệm độ nhạy.

### Câu 2: Đề tài đăng ký là "3 mùa vụ ở ĐBSCL", vì sao lại chia thành Tuyến A (13 tỉnh) và Tuyến B (3 tỉnh)? Có bị thiếu dữ liệu không?
- **Trả lời:** Không phải thiếu mà là **phản ánh đúng cấu trúc công bố thực tế của Cục Thống kê Quốc gia (NSO)**. NSO công bố đủ 13/13 tỉnh nhưng **gộp chung Hè Thu và Thu Đông thành 1 cột**, chỉ tách riêng Đông Xuân. Vì vậy nhóm thiết kế **2 tuyến song hành**:
  - **Tuyến A (13/13 tỉnh, 257 dòng):** Bao phủ toàn diện không gian ĐBSCL (`127` ĐX + `130` cụm HT–TĐ) để phát hiện hạn mặn ven biển.
  - **Tuyến B (An Giang, Kiên Giang, Cần Thơ — 90 dòng):** Khai thác NGTK cấp tỉnh có tách riêng đủ 3 vụ, và 3 tỉnh này đại diện tới **40,5% tổng sản lượng lúa toàn ĐBSCL**, cộng thêm **7 dòng ngoại kiểm địa lý OOD** ở Tiền Giang, Vĩnh Long, Cà Mau.
  - Riêng `3` dòng khuyết ở Tuyến A ĐX là của **Cà Mau (2015, 2016, 2020)** do địa phương ngừng gieo/mất trắng vì mặn — nhóm **không bịa số để điền vào**.

### Câu 3: Tại sao không xóa 2 điểm ngoại lệ cực đoan Bến Tre 2016 (`0,05`) và 2020 (`0,04`) cho mô hình đẹp hơn?
- **Trả lời:** Vì đó **không phải lỗi nhập liệu** mà là **thảm họa hạn mặn lịch sử có thật** được kiểm toán chéo từ Niên giám Thống kê (kiểm định $3\sigma$ cho $z = -5{,}49$ và $-5{,}50$). Nếu xóa bỏ để làm đẹp $R^2$/MAE sẽ vi phạm đạo đức phân tích dữ liệu và che giấu rủi ro lớn nhất của ĐBSCL. Thay vào đó, nhóm giữ nguyên số liệu gốc, gắn cờ `domain_outlier_flag`, báo cáo minh bạch ở **2 chế độ Dual-Regime (`127` dòng đầy đủ vs `125` dòng loại 2 điểm mất trắng)** và chọn hàm mất mát **Huber Loss** chống nhiễu ngoại lệ.

### Câu 4: Nghịch lý Simpson trong đề tài cụ thể là gì? Tại sao nó quan trọng?
- **Trả lời:** Khi gộp chung 3 mùa vụ của Tuyến B (`n = 90`) mà không kiểm soát yếu tố mùa vụ, dữ liệu tạo ra ảo giác phản khoa học: **Tổng lượng mưa tương quan âm mạnh (`r = -0,74`)**, còn **Số ngày khô (`+0,88`) và Số ngày nóng >35°C (`+0,48`) lại tương quan dương** với năng suất — nghe như lúa càng khô nóng càng tốt! Nguyên nhân là **vụ Đông Xuân có năng suất cao nhất (`7,33 t/ha`) lại rơi vào mùa khô**. Khi nhóm khử hiệu ứng cố định `Tỉnh × Vụ`, toàn bộ **`8/8` biến khí tượng lập tức đảo dấu hoàn toàn**: lượng mưa chuyển thành **dương (`+0,37, p = 0,0003`)**, mưa lớn thành **dương (`+0,38`)**, còn khô nóng chuyển thành âm. Phát hiện này chứng minh **bắt buộc phải tách/khử mùa vụ** trước khi mô hình hóa.

### Câu 5: Data Card của nhóm có những nội dung gì? Dữ liệu này có rủi ro đạo đức hay quyền riêng tư nào không?
- **Trả lời:** Nhóm lập riêng tài liệu [DATA_CARD.md](../docs/DATA_CARD.md) gồm đủ 5 phần: thông tin tổng quan, 6 nguồn gốc kèm giấy phép mở (`NSO, NASA POWER, GADM v4.1, NOAA PSL, RiceAtlas`), mô tả biến & cờ kiểm toán, 5 hạn chế đã biết (3 dòng khuyết thật Cà Mau, số liệu 2024 sơ bộ, chưa có độ mặn `g/l`, cỡ mẫu tỉnh nhỏ), và **đạo đức/quyền riêng tư**: dữ liệu hoàn toàn ở cấp tổng hợp hành chính tỉnh và vệ tinh lưới rộng nên có **`0` dữ liệu định danh cá nhân (`0 PII`)**; rủi ro đạo đức duy nhất cần cảnh báo là **ngụy biện sinh thái** (không suy diễn năng suất cấp tỉnh xuống từng hộ nông dân) và không dùng Dashboard thay thế bản tin cảnh báo mặn chính thức.

---

## NHÓM B — CÂU HỎI VỀ TIỀN XỬ LÝ, THIẾT LẬP THỰC NGHIỆM & OLS (Giàu + An)

### Câu 6: Nhóm chống rò rỉ dữ liệu (Data Leakage) bằng những cách cụ thể nào?
- **Trả lời:** Nhóm thực hiện **4 chốt chặn chống leakage**:
  1. **Cấm biến chứa thông tin target:** Loại bỏ tuyệt đối `area_ha` và `production_t` khỏi đầu vào $X$ (vì $y = \text{Sản lượng} / \text{Diện tích}$).
  2. **Chia tập theo thời gian `Past → Future`, tuyệt đối không shuffle:** `Train 2015–2020`, `Expanding-Window CV 2019–2022`, và `Test khóa kín 2023–2024` (không dùng dữ liệu tương lai để đoán quá khứ).
  3. **Fit tiền xử lý chỉ trên Train:** Trung vị nhóm `Tỉnh × Vụ` và độ lệch chuẩn `std` chỉ tính từ dữ liệu quá khứ rồi mới áp sang `Val`/`Test`.
  4. **Không nhìn trộm Test để chọn mô hình:** Mọi lựa chọn siêu tham số và chọn mô hình thắng cuộc đều quyết định trên Expanding-Window CV (`2019–2022`).

### Câu 7: Vì sao nhóm chỉ dùng 5 biến khí tượng mà không đưa hết 14 biến vào mô hình?
- **Trả lời:** Trong 14 biến khí tượng thô, có tới `12` cặp tương quan chéo $|r| \ge 0{,}79$ (như nhiệt độ cực đại và số ngày >35°C có $r = 0{,}962$), đẩy **VIF cực đại lên `53,47`** (`> 10`, vi phạm nặng đa cộng tuyến GĐ3). Nếu đưa hết 11 biến vào OLS (như bảng Phụ lục B1), `VIF` vọt lên `353,84` làm OLS bị bất ổn và tăng lỗi CV lên `0,2520`. Nhóm áp dụng đủ **3 giải pháp**: dùng biến tổng hợp vật lý **`VPD`** (gộp nhiệt độ & độ ẩm), giữ **5 đặc trưng vật lý trực giao** (`VPD, Mưa vụ, Gió 2m, Mưa 90n tiền vụ, ENSO ONI`), và dùng phạt **Ridge/Lasso** → kéo **VIF giảm từ `53,47` xuống chỉ còn `2,72`**.

### Câu 8: Kiểm định 4 giả định OLS (`GĐ1–GĐ4`) mang lại giá trị thực tế gì cho quyết định chọn mô hình?
- **Trả lời:** Kiểm định 4 giả định đóng vai trò **bằng chứng toán học giải thích vì sao phải vượt lên khỏi OLS cơ bản**:
  - Trên Tuyến A Đông Xuân (`n = 127`), kiểm định **GĐ2 (Shapiro-Wilk)** bác bỏ mạnh phân phối chuẩn phần dư ($p < 10^{-10}$) do đuôi cực đoan hạn mặn Bến Tre — bằng chứng trực tiếp buộc phải chuyển từ bình phương sai số (OLS) sang hàm mất mát vững **Huber Loss**.
  - Trên cụm Hè Thu–Thu Đông (`n = 130`), kiểm định **GĐ4 (White test, $p = 0{,}033$)** phát hiện phương sai phần dư thay đổi → buộc phải báo cáo sai số chuẩn vững **HC3** thay vì SE cổ điển.

### Câu 9: Giải thích ý nghĩa 5 độ đo `MAE, MSE, RMSE, MAPE, R²` và vì sao nhóm lấy `MAE` làm tiêu chí chính?
- **Trả lời:**
  - **MAE (`tấn/ha`):** Sai số tuyệt đối trung bình — dễ hiểu nhất với người làm nông nghiệp (*"dự báo lệch trung bình 0,14 tấn/ha"*) và **không bị 1–2 năm thiên tai làm méo quá mức**, nên nhóm chọn làm độ đo chính trên CV.
  - **MSE & RMSE (`tấn/ha`):** Bình phương sai số nên phạt rất nặng các lỗi lớn (như cú sốc mặn).
  - **MAPE (`%`):** Sai số tương đối theo phần trăm (`~2,17%` trên Tuyến B — cực kỳ trực quan khi so sánh giữa các vụ có nền năng suất khác nhau).
  - **$R^2$:** Tỷ lệ biến thiên năng suất mô hình giải thích được (`0,954` trên Test Tuyến B; âm `-0,145` ở `Mean Predictor` chứng tỏ đoán 1 hằng số tệ hơn cả trung bình Test).

---

## NHÓM C — CÂU HỎI VỀ SO SÁNH MÔ HÌNH, PHÂN TÍCH LỖI & ĐỘ NHẠY (Phụ trách chính: An)

### Câu 10: Vì sao trên Tuyến B lại có tới 3 Baseline (`Mean Predictor`, `Baseline Mean Group`, `Baseline Median`)?
- **Trả lời:** Nhóm thiết kế bậc thang Baseline tăng dần độ khó để chứng minh mô hình thực sự có giá trị:
  1. **`Mean Predictor` (`0,645 CV / 0,695 Test`):** Đúng chuẩn Baseline tối thiểu của môn học (đoán 1 hằng số trung bình duy nhất).
  2. **`Baseline_Mean_Group` (`0,294 / 0,326`):** Đoán bằng trung bình riêng của từng cặp `Tỉnh × Vụ`.
  3. **`Baseline_Median` (`0,262 / 0,300`):** Dùng trung vị để bền vững hơn trước ngoại lệ — là **mốc đối chứng khó nhất**. Mô hình **`Huber+Trend` (`0,1771 CV`)** và **`Ridge+Trend` (`0,1369 Test`)** vượt sâu cả 3 mốc Baseline này (giảm `72–80%` so với Mean Predictor và `32–54%` so với Baseline Median).

### Câu 11: Tại sao các mô hình hiện đại như `Random Forest`, `Gradient Boosting`, `SVR-RBF` và `MLP` lại thua `Huber` và `Ridge`?
- **Trả lời:** Có **3 lý do bản chất dữ liệu và thuật toán**:
  1. **Cỡ mẫu bảng cấp tỉnh nhỏ (`n = 72` dev Tuyến B):** Các mô hình phi tuyến nhiều tham số rất dễ học thuộc nhiễu (*high variance*). Minh chứng rõ nhất là **`SVR-RBF`**: lỗi Train cực thấp (`0,078`), nhưng ra Test 2023–2024 vọt lên **`0,3372`** (overfit nặng, tệ hơn cả Baseline!).
  2. **Khả năng ngoại suy xu hướng thời gian:** Năng suất lúa ĐBSCL tăng đều theo tiến bộ kỹ thuật qua từng năm (`year_z`). Họ Cây (`Decision Tree`, `Random Forest`, `GBR`) chia không gian thành các bậc thang hằng số nên **không ngoại suy vượt trần** ở các năm tương lai `2023–2024` tốt bằng hồi quy tuyến tính.
  3. **Hiệu quả tốc độ & giải thích:** `Huber/Ridge` chạy nhanh gấp **3 lần** `Random Forest` (`169–191 ms` vs `569 ms`) và đọc rõ hệ số từng yếu tố thời tiết, còn `MLP` là hộp đen và không vượt được `Huber` trên CV.

### Câu 12: Nhìn bảng Tuyến B thấy `MLP_Tanh` có Test MAE (`0,1237`) và `Structural+Trend` (`0,1335`) thấp hơn `Huber+Trend` (`0,1447`), sao không chọn chúng làm mô hình tốt nhất?
- **Trả lời:** Đây chính là **kỷ luật chống nhìn trộm tập Test**! Tập Test `2023–2024` chỉ có `18` dòng và bị khóa kín khi chọn mô hình. Nếu thấy Test thấp rồi quay lại chọn `MLP_Tanh` sẽ phạm lỗi **data snooping (chọn theo Test)**. Trên **Expanding-CV (2019–2022)**, **`Huber+Trend` (`0,1771`)** vượt rõ cả `Structural+Trend` (`0,1988`) lẫn `MLP_Tanh` (`0,2061`). Hơn nữa, lý do `Structural+Trend` (không có khí tượng) sát nút `Ridge+Trend` (`0,1335` vs `0,1369`) trên Test 2023–2024 mang một ý nghĩa nghiệp vụ rất hay: **năm El Niño 2024 nông dân ĐBSCL đã chủ động xuống giống sớm né mặn** nên năng suất giữ vững theo xu hướng tăng mà không bị sập như El Niño 2016!

### Câu 13: Nghịch lý mưa Bến Tre 2015 vs 2020 chứng minh điều gì?
- **Trả lời:** Khi kiểm tra phần dư LOYO 10 năm trên 13 tỉnh Đông Xuân, `5/5` lỗi dự báo nặng nhất đều rơi vào vùng ven biển (Bến Tre 2020: `-5,05`, Bến Tre 2016: `-4,71`, Cà Mau 2017: `-3,12`, Trà Vinh `-2,98 / -2,12`). So sánh riêng tỉnh **Bến Tre**, năm 2020 có ENSO (`+0,72`) và độ khô VPD (`0,801`) gần giống hệt năm 2015 (`+0,70`; `0,813`), thậm chí **mưa 90 ngày tiền vụ năm 2020 còn nhiều hơn năm 2015 tới `+44%` (`717` vs `498 mm`)**. Vậy mà năm 2015 đạt `5,09 tấn/ha`, còn 2020 mất trắng `0,04 tấn/ha`. Điều này chứng minh bằng thực nghiệm rằng mất mùa ven biển là **biến bỏ sót xâm nhập mặn từ dòng chảy thượng nguồn sông Mê Kông (OVB)**, không thể dự báo chỉ bằng lượng mưa tại tỉnh.

### Câu 14: Vì sao nhóm phải chạy độ nhạy tham số $\alpha$, độ nhạy lịch `±10/±15 ngày` và ngoại kiểm OOD?
- **Trả lời:** Nhằm kiểm chứng rằng **kết quả của nhóm không hề mong manh hay "ăn may"**:
  1. **Độ nhạy siêu tham số $\alpha$ (Hình `08`):** Sai số của `Huber` (`0,178–0,183`) và `Ridge` phẳng đều trên cả dải rộng $\alpha \in [1; 50]$ — chứng tỏ mô hình rất bền, không phụ thuộc 1 giá trị tinh chỉnh duy nhất.
  2. **Độ nhạy lịch `±10/±15 ngày` & Không gian (Hình `04`, `540` dòng):** Vì mỗi huyện có thể sạ sớm hoặc trễ 1–2 tuần so với khung lịch chung. Kết quả cho thấy trên cả 6 kịch bản dịch ngày, `Ridge+Trend` và `Huber` luôn thắng Baseline, và khí tượng **trọng số diện tích GADM (Zonal)** chính xác hơn lấy 1 điểm tọa độ.
  3. **Ngoại kiểm OOD (`7` dòng tỉnh ngoài, Hình `06`):** Áp mô hình 3 tỉnh thượng nguồn sang Tiền Giang, Vĩnh Long, Cà Mau vẫn giảm **`23,6%`** sai số (`0,188 → 0,144`), đồng thời cho thấy giới hạn tổng quát hóa ở vùng ven biển Cà Mau (lệch dương `+0,31 tấn/ha`).

---

## NHÓM D — CÂU HỎI CÁ NHÂN, AI USE LOG & TÁI LẬP (Bắt buộc Khối 4 Rubric)

### Câu 15: Nhóm sử dụng Chatbot AI vào những việc gì? Làm sao thầy biết nhóm không sao chép mù quáng và có thí nghiệm tự thiết kế?
- **Trả lời:** Nhóm khai báo đầy đủ trong [AI_USE_AND_CONTRIBUTION_LOG.md](../docs/AI_USE_AND_CONTRIBUTION_LOG.md). Nhóm dùng AI đúng phạm vi cho phép: giải thích thuật toán thống kê, gợi ý cấu trúc mã nguồn Python/HTML, sửa lỗi và vẽ biểu đồ 300 DPI. Nhóm **tự kiểm chứng 100% dữ liệu gốc** từ Niên giám Thống kê và NASA POWER kèm mã băm SHA-256, đối soát từng con số từ CSV đầu ra, và **tự thiết kế 3 thí nghiệm riêng cho ĐBSCL**: *(1) Độ nhạy lịch `±10/±15 ngày` & `Zonal vs 1 điểm`*, *(2) Dual-Regime `127 vs 125` + cặp đối chứng Bến Tre 2015 vs 2020 & El Niño 2016 vs 2024*, *(3) Ngoại kiểm địa lý OOD 7 dòng & chuyển giao 10 tỉnh*.

### Câu 16: Hai bạn phân công công việc thế nào? Nếu bây giờ cần chạy lại toàn bộ đồ án trên máy khác thì làm sao?
- **Trả lời:** Nhóm chia đều **50% / 50%** trong `Contribution Log`: **Giàu (`3123410088`)** phụ trách dữ liệu lúa NSO/NGTK tỉnh, `DATA_CARD`, EDA/Nghịch lý Simpson, kiểm định OLS `GĐ1–GĐ4`, biên tập Báo cáo 12 mục và Slide 1–6; **An (`3123410004`)** phụ trách khí tượng NASA/GADM/ONI, thiết lập Past→Future, so sánh đa mô hình Hồi quy, phân tích lỗi LOYO & độ nhạy, Dashboard offline, Notebook và Slide 7–12 + Demo. Cả hai cùng kiểm duyệt chéo toàn bộ kết quả.
- **Tái lập trên máy khác (100% offline):** Cài thư viện theo `requirements.txt` (`Python 3.10.9`, `RANDOM_SEED = 42`), rồi chạy đúng 3 lệnh: (1) `run_cleaning_pipeline.ps1` → kiểm cổng sạch PASS, (2) `python scripts/run_eda_and_modeling.py` → xuất đủ 20 bảng CSV/JSON và 8 biểu đồ 300 DPI, (3) `python scripts/build_dashboard.py` → dựng lại `dashboard/index.html`.
