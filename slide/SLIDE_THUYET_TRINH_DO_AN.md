# Kịch bản Thuyết trình Đồ án 15 Phút (12 Slide Chính + 3 Phụ lục — Thuần Hồi quy)

> **Học phần:** Phân tích dữ liệu — Khoa CNTT, ĐH Sài Gòn (**CBGD: Phan Thành Huấn**)  
> **Trình chiếu kèm:** [SLIDE_BAO_CAO_DO_AN_SGU.html](SLIDE_BAO_CAO_DO_AN_SGU.html) & Demo trực tiếp [dashboard/index.html](../dashboard/index.html)  
> **Phân bổ chuẩn 15 phút:**
> - **Lê Thị Ngọc Giàu (`3123410088`) — Slide 1 → 6 (`6 phút 15 giây`):** Bối cảnh & 4 câu hỏi nghiên cứu · Dữ liệu & Data Card · EDA & Ngoại lệ $3\sigma$ · Nghịch lý Simpson & Đa cộng tuyến · Tiền xử lý chống leakage & Thiết lập thực nghiệm.
> - **Trần Ngọc An (`3123410004`) — Slide 7 → 12 (`8 phút 45 giây`, gồm `2 phút` Demo Dashboard):** Kiểm định OLS GĐ1–GĐ4 · So sánh đa phương pháp Hồi quy Tuyến B & Tuyến A · Phân tích lỗi LOYO & Nghịch lý Bến Tre · Độ nhạy $\alpha$/Lịch/OOD · Demo Dashboard & Kết luận.

---

## PHẦN 1 — LÊ THỊ NGỌC GIÀU (Slide 1 → 6 | `0:00 – 6:15`)

### Slide 1 — Trang bìa (`0:00 – 0:45`, 45 giây)
> "Em xin kính chào Thầy và các bạn. Em là Lê Thị Ngọc Giàu, đại diện nhóm cùng bạn Trần Ngọc An trình bày đồ án môn Phân tích Dữ liệu: **Phân tích mối liên hệ giữa khí tượng và năng suất lúa ở Đồng bằng sông Cửu Long theo ba mùa vụ giai đoạn 2015–2024**. Toàn bộ đồ án của nhóm tập trung vào **một bài toán trọng tâm là Hồi quy (Regression)** theo trục thời gian, so sánh công bằng nhiều kỹ thuật hồi quy khác nhau trên toàn vùng **13/13 tỉnh ĐBSCL** và đóng gói thành ứng dụng Dashboard offline có thể tái lập 100%."

### Slide 2 — Bối cảnh, Bài toán Hồi quy & 4 Câu hỏi nghiên cứu (`0:45 – 1:45`, 1 phút)
> "Vì sao nhóm chọn đề tài này? ĐBSCL là vựa lúa lớn nhất nước nhưng 3 mùa vụ lại diễn ra trong điều kiện thời tiết hoàn toàn trái ngược nhau: **Đông Xuân** rơi vào mùa khô, năng suất cao nhất nhưng dễ gặp xâm nhập mặn ven biển; **Hè Thu** chuyển sang mùa mưa, dễ gặp nắng nóng trên 35°C; còn **Thu Đông** là mùa mưa lũ, rất sợ gió mạnh làm đổ ngã. Nếu phân tích thô bằng cách gộp chung 3 vụ sẽ rơi ngay vào **Nghịch lý Simpson**, còn nếu dùng mô hình học máy phức tạp trên chuỗi cấp tỉnh cỡ mẫu nhỏ thì rất dễ quá khớp.
> Do đó, nhóm đặt ra **4 câu hỏi nghiên cứu cốt lõi**: (1) Nút thắt khí tượng của 3 vụ khác nhau ra sao? (2) Trong họ bài toán Hồi quy, kỹ thuật nào tốt nhất về cả sai số, tốc độ và khả năng giải thích? (3) Mô hình sai nặng nhất ở đâu và nguyên nhân vật lý là gì? (4) Kết quả có đứng vững qua các phép kiểm định độ nhạy không? Nhóm cũng nhấn mạnh đây là nghiên cứu **hồi cứu định lượng**, phục vụ học thuật, khuyến nông và doanh nghiệp lúa gạo tham khảo, không kết luận nhân quả tuyệt đối."

### Slide 3 — Dữ liệu đa nguồn, 2 Tuyến song hành & Data Card (`1:45 – 2:45`, 1 phút)
> "Về dữ liệu, nhóm tổng hợp **5 nguồn chính thống**: Niên giám Thống kê Quốc gia (NSO) cho 13 tỉnh (đã nâng cấp số liệu 2019 từ sơ bộ lên chính thức theo NGTK 2021), NGTK cấp tỉnh để tách riêng 3 mùa vụ, khí tượng ngày từ vệ tinh **NASA POWER (21 ô lưới)**, ranh giới **GADM v4.1** để tính **trung bình trọng số diện tích** từng tỉnh thay vì chỉ chấm 1 điểm, và chỉ số **ENSO (NOAA ONI)**.
> Dữ liệu được tổ chức thành **2 tuyến song hành**: **Tuyến A** phủ toàn bộ 13 tỉnh với `127` dòng Đông Xuân (khuyết thật 3 dòng Cà Mau ngừng gieo, nhóm không bịa nội suy) và `130` dòng cụm Hè Thu–Thu Đông; **Tuyến B** tách riêng đủ 3 mùa vụ gồm `90` dòng tại An Giang, Kiên Giang, Cần Thơ — 3 tỉnh này chiếm tới **40,5% tổng sản lượng lúa cả vùng** — kèm `7` dòng ngoại kiểm ngoài mẫu và `540` dòng kiểm định độ nhạy lịch. Toàn bộ bảng đạt `0%` thiếu, lưu mã băm `SHA-256`, và theo **Data Card**, dữ liệu hoàn toàn ở cấp tổng hợp tỉnh nên **không chứa dữ liệu cá nhân (`0 PII`)**."

### Slide 4 — EDA: Phân bố 3 vụ & Ngoại lệ thiên tai $3\sigma$ (`2:45 – 4:00`, 1 phút 15 giây)
> "Bước sang khám phá dữ liệu ở Hình 01: bên trái là Tuyến B cho thấy phân bậc rất rõ — **Đông Xuân cao nhất (`7,33 tấn/ha`) > Hè Thu (`5,69`) > Thu Đông (`5,51`)**, tuy nhiên vụ Thu Đông lại có tốc độ tăng trưởng kỹ thuật nhanh nhất (`+0,078 tấn/ha/năm`).
> Bên phải là toàn bộ 13 tỉnh Đông Xuân. Khi chạy kiểm định ngoại lệ **$3\sigma$**, Tuyến B thượng nguồn có **`0` điểm ngoại lệ**, còn Tuyến A bắt trúng **`4` cú sốc lịch sử ở ven biển**, nổi bật là **Bến Tre ĐX 2016 (`0,05 tấn/ha`, $z = -5{,}49$)** và **2020 (`0,04 tấn/ha`, $z = -5{,}50$)** cùng **Cà Mau 2017 (`3,00`)**. Quyết định nghiệp vụ của nhóm là **tuyệt đối không xóa mù quáng thiên tai thật** để làm đẹp số liệu, mà gắn cờ đánh giá song song **Dual-Regime (`127` vs `125`)** và ưu tiên mô hình vững **Huber Loss**."

### Slide 5 — Phát hiện KDD 1: Nghịch lý Simpson & Đa cộng tuyến (`4:00 – 5:15`, 1 phút 15 giây)
> "Phát hiện ấn tượng nhất ở giai đoạn EDA là **Nghịch lý Simpson** trên Hình 02. Nếu ta gộp chung 3 vụ và tính tương quan thô, số liệu tạo ra ảo giác ngược đời: càng mưa nhiều năng suất càng giảm (`r = -0,74`), còn càng nhiều ngày khô (`+0,88`) và nóng trên 35°C (`+0,48`) năng suất lại càng tăng — chỉ vì vụ Đông Xuân năng suất cao rơi vào mùa khô! Nhưng ngay khi nhóm **khử hiệu ứng cố định `Tỉnh × Vụ`**, toàn bộ **`8/8` biến khí tượng lập tức đảo dấu hoàn toàn**: lượng mưa thành dương (`+0,37, p = 0,0003`), mưa lớn thành dương (`+0,38`), còn khô nóng thành âm.
> Lúc này nút thắt riêng của từng vụ hiện ra rất rõ: **Đông Xuân** cần mưa 90 ngày tiền vụ (`+0,41`); **Hè Thu** sợ nắng nóng khô hạn (ngày khô `-0,51`, VPD `-0,42`); còn **Thu Đông** sợ nhất **gió 2m (`-0,61`)** gây đổ ngã. Đồng thời, tập khí tượng thô bị đa cộng tuyến cực nặng (**VIF = `53,47`**). Nhóm áp dụng đủ 3 cách: tạo biến tổng hợp **VPD**, rút gọn còn **5 đặc trưng vật lý trực giao**, kết hợp phạt **Ridge/Lasso** — kéo **VIF xuống chỉ còn `2,72`**."

### Slide 6 — Tiền xử lý chống Leakage & Thiết lập thực nghiệm (`5:15 – 6:15`, 1 phút)
> "Để mọi so sánh mô hình hoàn toàn công bằng, nhóm đặt kỷ luật chống rò rỉ dữ liệu nghiêm ngặt: **cấm tuyệt đối** đưa diện tích (`area_ha`) và sản lượng (`production_t`) vào đầu vào; **không xáo trộn ngẫu nhiên (no shuffle)** mà chia thẳng theo trục thời gian `Quá khứ → Tương lai`: `Train 2015–2020`, `Expanding-Window CV 2019–2022` để chỉnh tham số và chọn mô hình, còn `Test 2023–2024` khóa kín hoàn toàn đến phút cuối. Mọi phép chuẩn hóa đều chỉ học trên tập Train và cố định `seed = 42`.
> Nhóm so sánh từ **Baseline bắt buộc (`Mean Predictor` → `Group Median`)**, qua **OLS cơ bản**, sang **Ridge/Lasso/Huber**, tới **Decision Tree, Random Forest, Gradient Boosting, SVR và MLP** trên đủ **5 độ đo (`MAE`, `MSE`, `RMSE`, `MAPE`, `R²`)**, tốc độ chạy và khả năng giải thích. Em xin mời bạn Trần Ngọc An tiếp tục trình bày phần kiểm định mô hình, phân tích lỗi và demo Dashboard ạ."

---

## PHẦN 2 — TRẦN NGỌC AN (Slide 7 → 12 + Demo | `6:15 – 15:00`)

### Slide 7 — Kiểm định 4 Giả định OLS (`GĐ1–GĐ4`) (`6:15 – 7:15`, 1 phút)
> "Cảm ơn phần trình bày của Giàu. Trước khi tin tưởng vào Hồi quy tuyến tính cơ bản (OLS), nhóm kiểm định đủ **4 giả định thống kê (`GĐ1–GĐ4`)** ở Hình 07.
> Kết quả cho thấy 2 bằng chứng toán học rất rõ: Thứ nhất, trên Tuyến A Đông Xuân 13 tỉnh (`n = 127`), 2 năm mất trắng Bến Tre kéo lệch nặng phần dư khiến **Shapiro-Wilk bác bỏ phân phối chuẩn với $p < 10^{-10}$** — khi tách 2 điểm này, chỉ số **AIC giảm ngay `107,8` điểm**. Thứ hai, trên cụm Hè Thu–Thu Đông (`n = 130`), kiểm định **White ($p = 0,033$)** phát hiện phương sai phần dư thay đổi. Chính hai vi phạm này là cơ sở toán học bắt buộc chúng em phải nâng cấp từ OLS thuần sang **Huber Loss** (vững trước ngoại lệ), **Ridge/Lasso** và sai số chuẩn vững **HC3**."

### Slide 8 — Kết quả So sánh Đa kỹ thuật Hồi quy — Tuyến B (`7:15 – 8:45`, 1 phút 30 giây)
> "Trên Tuyến B 3 vụ tách riêng (`n = 90`), bảng so sánh 9 họ kỹ thuật hồi quy cho thấy một bức tranh phân hóa rất sắc nét:
> - **Mốc Baseline:** `Mean Predictor` đoán 1 hằng số có lỗi CV `0,645` và Test `0,695 tấn/ha` ($R^2$ âm `-0,145`); `Baseline_Median` theo từng Tỉnh–Vụ hạ xuống còn `0,262` (CV) và `0,300` (Test).
> - **Nhóm dẫn đầu:** Chọn đúng kỷ luật trên **Expanding-CV**, **`Huber_Anomaly_Ortho5_Trend`** về nhất toàn bảng với **CV MAE = `0,1771`** — giảm **`72,5%`** so với Mean Predictor và **`32,5%`** so với Baseline Median (khoảng tin cậy Bootstrap 95% nằm hoàn toàn dưới `0`). Trên Test khóa kín `2023–2024`, **`Ridge` và `Lasso + Trend`** đạt **MAE `0,1369–0,1374`**, **MAPE chỉ `2,17%`**, **$R^2 = 0,954$** — giảm trên **`54%`** sai số so với Baseline ở cả 3 vụ (`Đông Xuân -59,6%`, `Hè Thu -32,5%`, `Thu Đông -76,5%`).
> - **Vì sao mô hình phức tạp lại thua?** Họ Cây (`Decision Tree`, `Random Forest`, `GBR`) chia bậc thang nên không ngoại suy xu hướng tăng tuyến tính năm 2023–2024 tốt bằng tuyến tính, lại chạy chậm gấp **3 lần** (`569 ms` vs `169 ms`). Đặc biệt **`SVR-RBF`** là bằng chứng kinh điển của **overfitting**: Train cực thấp (`0,078`) nhưng ra Test vọt lên **`0,3372`**, tệ hơn cả Baseline! Còn `MLP` vừa kém hơn trên CV vừa là hộp đen khó giải thích."

### Slide 9 — Kết quả Tuyến A (13 Tỉnh ĐBSCL — Dual-Regime) & Diễn giải (`8:45 – 10:00`, 1 phút 15 giây)
> "Mở rộng ra toàn vùng **13/13 tỉnh ĐBSCL** ở Hình 03C, sức mạnh của **Huber Loss** càng thể hiện tuyệt đối. Ở chế độ đầy đủ `127` dòng có hạn mặn, **OLS thuần bị sập nặng (`CV = 0,7180`)**, thua cả Baseline (`0,5070`) tới `+41%`. Trong khi đó, **`Huber` về nhất toàn bộ 15 cấu hình ở cả 2 chế độ**: `0,4482` trên 127 dòng và `0,3519` trên 125 dòng. Trên cụm Hè Thu–Thu Đông (`130` dòng), **`Ridge (0,1883)`** và **`Huber+Trend (0,1904, MAPE 3,88%)`** tiếp tục dẫn đầu.
> Không chỉ chính xác và chạy dưới `0,2 giây`, mô hình còn **giải thích minh bạch từng hệ số**: xu hướng kỹ thuật `year_z (+0,125)` là động lực tăng lớn nhất, trong khi `gió 2m (-0,050)` và `ENSO ONI (-0,065)` kéo giảm năng suất, còn `lượng mưa (+0,017)` tác động tích cực."

### Slide 10 — Phân tích Lỗi LOYO 10 năm: Nghịch lý Bến Tre & Thích ứng 2024 (`10:00 – 11:30`, 1 phút 30 giây)
> "Để trả lời câu hỏi 3 — *mô hình sai lớn nhất ở đâu và vì sao?* — nhóm chạy kiểm tra chéo loại trừ từng năm (**LOYO**) suốt 10 năm Đông Xuân ở Hình 05. Kết quả rất đáng chú ý: **`5/5` sai số âm lớn nhất toàn vùng tập trung 100% ở 3 tỉnh ven biển**: Bến Tre 2020 (`-5,05`), Bến Tre 2016 (`-4,71`), Cà Mau 2017 (`-3,12`) và Trà Vinh 2020/2016 (`-2,98 / -2,12`).
> Nhìn sang biểu đồ B bên phải — đây là **Nghịch lý mưa Bến Tre** mà nhóm tự phát hiện: so sánh chính Bến Tre năm 2015 và 2020, cả ENSO (`+0,70` vs `+0,72`) và độ khô VPD (`0,81` vs `0,80`) gần như giống hệt nhau, thậm chí **năm 2020 mưa tiền vụ còn nhiều hơn năm 2015 tới `+44%`**, vậy mà 2015 đạt `5,09 tấn/ha` còn 2020 mất trắng `0,04 tấn/ha`! Điều này chứng minh bằng con số rằng thảm họa ven biển là **biến bỏ sót xâm nhập mặn từ lưu lượng thượng nguồn sông Mê Kông (OVB)**, không thể dự báo chỉ bằng mưa tại chỗ.
> Điểm sáng thứ hai là **dịch chuyển chế độ thích ứng**: trong đợt El Niño mạnh 2024, **12/12 tỉnh đều tăng vọt năng suất Đông Xuân so với El Niño 2016** (Bến Tre `+5,04`, Trà Vinh `+2,66`) nhờ chủ động xuống giống sớm né mặn và hệ thống cống kiểm soát mặn."

### Slide 11 — Kiểm định Độ nhạy Siêu tham số $\alpha$, Khung lịch & OOD (`11:30 – 12:30`, 1 phút)
> "Cuối cùng, nhóm kiểm chứng độ bền vững bằng **3 thí nghiệm tự thiết kế**:
> Thứ nhất, ở Hình 08A, đường sai số của **Huber và Ridge rất phẳng và ổn định trên dải rộng $\alpha$ từ `1` đến `50`**, chứng minh kết quả không hề do 'ăn may' tại một điểm tham số; còn **Lasso** chỉ suy thoái khi phạt quá mạnh ($\alpha > 0,1$) ép hết hệ số về 0.
> Thứ hai, ở Hình 04, khi dịch khung lịch thời vụ sớm hoặc trễ **`±10 đến ±15 ngày`** (6 kịch bản, `540` dòng), `Ridge+Trend` và `Huber` luôn thắng chắc Baseline, đồng thời phương pháp lấy khí tượng **trọng số diện tích GADM (Zonal)** chính xác hơn cách lấy 1 điểm tọa độ đơn lẻ.
> Thứ ba, khi mang mô hình 3 tỉnh thượng nguồn ra **ngoại kiểm trên 7 dòng tỉnh ngoài mẫu** (Tiền Giang, Vĩnh Long, Cà Mau), sai số vẫn giảm được **`23,6%`** (`0,188 → 0,144 tấn/ha`)."

### Slide 12 — Demo Trực tiếp Dashboard Offline (`12:30 – 14:30`, 2 phút) & Kết luận (`14:30 – 15:00`, 30 giây)
> *(Chuyển cửa sổ sang `dashboard/index.html` đã mở sẵn trên trình duyệt)*
> - **Tab 1 (30 giây):** "Đây là Dashboard offline 4 tab của nhóm. Khi em chọn tỉnh **Bến Tre**, ta thấy ngay hai cú sập $3\sigma$ năm 2016 và 2020. Ngay bên cạnh, khi bấm chuyển giữa *Tương quan thô* và *Tương quan thực*, toàn bộ **8/8 biến khí tượng lập tức lật ngược dấu** — minh họa trực tiếp Nghịch lý Simpson."
> - **Tab 2 (30 giây):** "Tab 2 tổng hợp bảng so sánh toàn bộ 21 mô hình Tuyến B và 15 mô hình Tuyến A với đủ 5 độ đo, thời gian chạy, bảng kiểm định OLS GĐ1–GĐ4 và đồ thị độ nhạy $\alpha$."
> - **Tab 3 (60 giây):** "Ở Tab 3, Dashboard đọc đúng trọng số thật của mô hình **Huber** và **Ridge**. Ví dụ em chọn **An Giang – vụ Thu Đông**, bấm kịch bản **Gió bão mạnh**: mô hình tính ngay năng suất giảm do gió 2m và vẽ thanh phân rã đóng góp từng biến rất minh bạch. Nếu chuyển sang **Bến Tre – Đông Xuân** và kéo **El Niño mạnh**, hệ thống tự bật cảnh báo biến bỏ sót **OVB xâm nhập mặn** nhắc người dùng theo dõi thêm độ mặn thực địa."
> *(Quay lại Slide 12 chốt 30 giây cuối)*
> "Tóm lại, đồ án đã trả lời trọn vẹn cả 4 câu hỏi nghiên cứu: làm sáng tỏ Nghịch lý Simpson, chứng minh ưu thế vượt trội của **Huber & Ridge/Lasso + Trend** trong bài toán Hồi quy cỡ mẫu nhỏ, định lượng OVB xâm nhập mặn ven biển và đóng gói hoàn chỉnh thành sản phẩm tái lập 100%. Hướng phát triển sắp tới nhóm đề xuất bổ sung số liệu độ mặn `g/l`, lưu lượng Tân Châu–Châu Đốc, nâng xuống cấp huyện kết hợp ảnh vệ tinh NDVI và mở rộng sang bài toán dự báo sớm trước thu hoạch. Nhóm em xin trân trọng cảm ơn Thầy và rất mong nhận được câu hỏi phản biện ạ!"
