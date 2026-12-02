# NHẬT KÝ SỬ DỤNG AI (AI USE LOG) & PHÂN CÔNG ĐÓNG GÓP (CONTRIBUTION LOG)

> **Học phần:** Phân tích dữ liệu — Khoa CNTT, Trường Đại học Sài Gòn (**CBGD: Phan Thành Huấn**)  
> **Đề tài:** Phân tích mối liên hệ giữa khí tượng và năng suất lúa ở Đồng bằng sông Cửu Long theo ba mùa vụ (2015–2024)  
> **Nhóm thực hiện:** Lê Thị Ngọc Giàu (`MSSV: 3123410088`) · Trần Ngọc An (`MSSV: 3123410004`)

---

## 1. Cam kết tuân thủ Quy định sử dụng Chatbot AI (Khối 4 Rubric môn học)

Nhóm thực hiện cam kết tuân thủ nghiêm ngặt quy định học thuật của học phần:
1. **Phạm vi được phép đã sử dụng:** Dùng công cụ AI để gợi ý cấu trúc pipeline phân tích, giải thích thuật toán hồi quy & kiểm định thống kê (OLS GĐ1–GĐ4, Ridge/Lasso/Huber, SVR/MLP), sinh mã nguồn mẫu Python/HTML, hỗ trợ gỡ lỗi (debugging), tinh chỉnh biểu đồ 300 DPI và chuẩn hóa bố cục trình bày báo cáo/slide.
2. **Nghiêm cấm tuyệt đối (nhóm không vi phạm):** Không bịa đặt hay làm giả bất kỳ dòng dữ liệu gốc hoặc con số thực nghiệm nào; không sao chép nguyên văn đoạn viết của AI mà không đọc hiểu và đối chiếu lại số liệu thực tế; không để AI quyết định thay câu hỏi nghiên cứu và lập luận nghiệp vụ nông nghiệp ĐBSCL.
3. **Tự kiểm chứng & Chịu trách nhiệm:** 100% dữ liệu gốc trong `data/raw/` đều do nhóm tự đối soát từ Niên giám Thống kê Việt Nam (NSO/GSO), NGTK các tỉnh, NASA POWER, GADM v4.1 và NOAA PSL kèm mã băm SHA-256; mọi bảng số liệu trong báo cáo và slide đều được xuất tự động từ mã nguồn chạy thực tế (`scripts/run_eda_and_modeling.py`) và kiểm tra chéo từng chỉ số.

---

## 2. Nhật ký sử dụng AI (AI Use Log)

| STT | Ngày sử dụng | Công cụ AI | Mục đích sử dụng | Nội dung yêu cầu & đầu ra chính | Cách nhóm kiểm chứng & hiệu chỉnh thủ công |
|---|---|---|---|---|---|
| 1 | 15/11/2026 | Antigravity AI Assistant | Lập kế hoạch thiết kế dữ liệu & chống rò rỉ | Trao đổi phương án tổ chức 2 tuyến dữ liệu song hành (`Tuyến A 13 tỉnh` + `Tuyến B 3 vụ tách riêng`) và quy trình kiểm toán 5 bước làm sạch | Nhóm tự đối chiếu lại với `DeTaiPTDL.pdf`, kiểm tra trực tiếp PDF Niên giám Thống kê 2015–2024 và xác nhận tính hợp lệ của 3 dòng khuyết Cà Mau ĐX |
| 2 | 19/11/2026 | Antigravity AI Assistant | Hỗ trợ sinh mã làm sạch & đối soát dữ liệu | Viết các script ghép nối chuỗi khí tượng NASA POWER theo trọng số diện tích GADM v4.1 và kiểm toán công thức `Sản lượng = Diện tích × Năng suất` | Chạy `scripts/run_cleaning_pipeline.ps1`, rà soát toàn bộ `56` dòng trong `rice_reconciliation_log.csv` và kiểm tra cổng `cleaning_verification_passed = true` |
| 3 | 22/11/2026 | Antigravity AI Assistant | Giải thích lý thuyết thống kê & viết mã EDA / Hồi quy | Hỗ trợ giải thích đa cộng tuyến VIF, Nghịch lý Simpson, 4 giả định OLS (Shapiro-Wilk, Breusch-Pagan, White, HC3) và thiết lập so sánh đa phương pháp Hồi quy trên Expanding-Window CV | Tự chạy mã `scripts/run_eda_and_modeling.py`, kiểm tra khớp giá trị từ CSV (`results/metrics/`) và phân tích ý nghĩa nông học của 4 phát hiện KDD |
| 4 | 27/11/2026 | Antigravity AI Assistant | Chuẩn hóa phạm vi thuần Hồi quy theo đúng mẫu môn học | Rà soát phiếu hướng dẫn và infographic của giảng viên; lược bỏ các tác vụ ngoài đề tài (Phân lớp, Gom cụm, Luật kết hợp) để tập trung sâu 100% vào bài toán **Hồi quy** với Baseline chuẩn (`Mean Predictor → OLS → Ridge/Lasso/Huber → Tree/RF/GBR/SVR/MLP`), bổ sung `MSE/MAPE`, `Runtime` và phân tích độ nhạy siêu tham số `alpha` | Tự kiểm tra đối chiếu từng mục với Infographic 12 bước và cấu trúc báo cáo 12 mục của giảng viên; chạy lại toàn bộ pipeline thuần Hồi quy và xác minh 8 biểu đồ 300 DPI |
| 5 | 02/12/2026 | Antigravity AI Assistant | Hỗ trợ phát triển Dashboard offline & định dạng báo cáo / slide | Tạo ứng dụng Dashboard HTML offline (`dashboard/index.html`) đọc trọng số thực tế của Huber/Ridge, xây dựng bộ 12 slide chính (+3 phụ lục) cho bài thuyết trình 15 phút và bộ câu hỏi tập dượt vấn đáp | Tự kiểm thử tương tác kéo thả What-If trên trình duyệt, đối soát từng con số trên slide với `master_analysis_summary.json`, và tự tập thuyết trình 15 phút + trả lời câu hỏi cá nhân |

---

## 3. Các thí nghiệm do nhóm tự thiết kế (Đáp ứng yêu cầu bắt buộc Khối 4)

Nhằm kiểm chứng độ bền vững vượt xa mức chạy thuật toán cơ bản, nhóm đã tự thiết kế **3 thí nghiệm khoa học chuyên biệt** cho đặc thù lúa ĐBSCL:
1. **Thí nghiệm 1 — Kiểm định độ nhạy khung lịch thời vụ & phương pháp gán không gian (`6` kịch bản, `540` dòng):** Tự xây dựng 5 cửa sổ dịch chuyển ngày gieo–thu hoạch (`0, -15, -10, +10, +15 ngày`) và so sánh phép gán khí tượng **trọng số diện tích GADM v4.1 (`Zonal`)** với cách lấy **1 điểm tọa độ trung tâm (`Single-point`)** để chứng minh kết luận hồi quy không phụ thuộc giả định khung lịch.
2. **Thí nghiệm 2 — Đánh giá song song Dual-Regime (`127` vs `125`) & Phân rã phần dư LOYO 10 năm (`track_a_dx_loyo_residuals_attribution.csv`):** Tự thiết kế phép so sánh cặp năm **Bến Tre 2015 vs 2020** (cùng ONI/VPD, mưa tiền vụ 2020 cao hơn `+44%` nhưng năng suất sập từ `5,09 → 0,04 tấn/ha`) và cặp **El Niño 2016 vs 2024** (`12/12` tỉnh tăng năng suất ĐX) để chứng minh định lượng biến bỏ sót xâm nhập mặn (OVB) và dịch chuyển chế độ thích ứng.
3. **Thí nghiệm 3 — Ngoại kiểm địa lý ngoài mẫu (`OOD 7 dòng` + Chuyển giao chéo 3 tỉnh thượng nguồn → 10 tỉnh còn lại):** Kiểm tra khả năng tổng quát hóa không gian của mô hình hồi quy huấn luyện ở vùng phù sa thượng nguồn khi áp sang vùng giữa và vùng ven biển nhạy mặn.

---

## 4. Nhật ký phân công & Tỷ lệ đóng góp (Contribution Log)

| Thành viên | MSSV | Vai trò chính & Hạng mục đảm nhận cụ thể | Minh chứng sản phẩm | Tỷ lệ đóng góp |
|---|---|---|---|---:|
| **Lê Thị Ngọc Giàu** | `3123410088` | - Xác định bài toán, câu hỏi nghiên cứu & hoàn thiện `DeTaiPTDL.pdf`.<br>- Thu thập, đối soát Niên giám Thống kê (NSO 13 tỉnh & NGTK 3 tỉnh tách 3 vụ), chuẩn hóa bảng lúa và lập `QUYET_DINH_LAM_SACH.md`, `DATA_CARD.md`.<br>- Phụ trách phân tích EDA, Nghịch lý Simpson, kiểm định 4 giả định OLS (GĐ1–GĐ4) & diễn giải nghiệp vụ 3 mùa vụ ĐBSCL.<br>- Chịu trách nhiệm chính biên tập Báo cáo 12 mục, Slide phần 1 (Bài toán → Dữ liệu → EDA → Tiền xử lý → Thiết lập thực nghiệm) và trả lời vấn đáp phần Dữ liệu/Thống kê/Nghiệp vụ. | `DeTaiPTDL.pdf`, `data/raw/`, `docs/QUYET_DINH_LAM_SACH.md`, `docs/DATA_CARD.md`, `docs/BAO_CAO_PHAN_TICH_VA_MO_HINH.md`, Slide 1–6 | **50%** |
| **Trần Ngọc An** | `3123410004` | - Thu thập & xử lý khí tượng lưới NASA POWER MERRA-2, ranh giới GADM v4.1, chỉ số NOAA ONI và lịch thời vụ 3 tiểu vùng (`DATA_DICTIONARY.md`).<br>- Thiết lập thực nghiệm Past→Future, Expanding-Window CV, chạy so sánh đa phương pháp Hồi quy (`Baseline → OLS → Ridge/Lasso/Huber → Tree/RF/GBR/SVR/MLP`), phân tích lỗi LOYO, độ nhạy `alpha` và độ nhạy lịch `±10/±15 ngày`.<br>- Xây dựng, kiểm thử Dashboard tương tác offline (`dashboard/index.html`), Notebook tái lập và quay/trình bày demo ứng dụng.<br>- Trình bày Slide phần 2 (Kết quả đa mô hình → Phân tích lỗi & Độ nhạy → Demo Dashboard → Kết luận) và trả lời vấn đáp phần Mô hình/Đánh giá/Lỗi. | `scripts/run_eda_and_modeling.py`, `scripts/build_dashboard.py`, `dashboard/index.html`, `notebooks/Mekong_Rice_Yield_Full_Analysis.ipynb`, `results/`, Slide 7–12 | **50%** |
| **Tổng cộng** | | **Hai thành viên cùng kiểm duyệt chéo toàn bộ số liệu, cùng lập `AI Use Log` và tập dượt phản biện 15 phút.** | Toàn bộ dự án | **100%** |

> *Xác nhận của nhóm sinh viên:* Mọi thành viên đều nắm vững quy trình từ dữ liệu đến mô hình và sẵn sàng trả lời tối thiểu 2 câu hỏi vấn đáp cá nhân theo quy định của giảng viên.
