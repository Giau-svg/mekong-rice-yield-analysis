# Sổ tay Phản biện & Thuyết trình — Dạng Hỏi Xoáy Tới Cùng (Văn nói dễ hiểu)

> **Đề tài:** *Phân tích mối liên hệ giữa khí tượng và năng suất lúa ở Đồng bằng sông Cửu Long theo ba mùa vụ (2015–2024)*  
> **Sinh viên:** Lê Thị Ngọc Giàu (`3123410088`) · Trần Ngọc An (`3123410004`) — **CBGD:** Phan Thành Huấn (ĐH Sài Gòn)  
> **Mở kèm khi tập:** [SLIDE_BAO_CAO_DO_AN_SGU.html](SLIDE_BAO_CAO_DO_AN_SGU.html) · [dashboard/index.html](../dashboard/index.html)  
> **Cách dùng:** Hai bạn đọc như **đóng vai vấn đáp thật**. Mỗi **Vấn đề** đi từ câu hỏi mở rồi **hỏi tới, vặn tới (`↳`) cho cạn ý** mới nhảy sang vấn đề tiếp theo. Câu nào có `🗣️` là đọc thành tiếng y vậy được luôn.

---

## Nhớ nhanh trước khi mở miệng

**4 cái bẫy tuyệt đối không dẫm phải:**
1. 🔴 **Đừng nói *"Kaggle chưa có"*!** Trên Kaggle **có** bộ tương tự (`locduke2910`). Cách nói đúng ở [Vấn đề 2](#vấn-đề-2--kaggle-có-chưa-sao-phải-tự-cào-tách-3-vụ-có-tự-bịa-không).
2. ✅ **Cà Mau trống vụ Đông Xuân `2015, 2016, 2018`** — năm `2020` **có số liệu** (`5,78 tấn/ha`). Đừng đọc nhầm thành `2020`.
3. 🟠 **Đừng nói *"tụi em nội suy ra ngày gieo–gặt"*!** Phải nói là **"gán khung cố định theo 3 tiểu vùng"**.
4. 🟠 **Đừng khẳng định chắc nịch *"năm 2024 tăng năng suất là nhờ xuống giống sớm né mặn"*!** Chỉ nói đó là **giả thuyết bối cảnh**, vì mình không có dữ liệu ngày gieo thực tế.

**6 cụm số vàng học thuộc lòng:**
- **Quy mô:** Tuyến A `13` tỉnh (`127` ĐX + `130` HT–TĐ = `257` dòng) · Tuyến B `3` vụ riêng (`90` dòng = **`40,5%`** sản lượng ĐBSCL) · `7` dòng OOD · `540` dòng độ nhạy · mỗi bảng chuẩn **`42` cột** · **`0%` ô trống** · **`0` thông tin cá nhân (`0 PII`)**.
- **Đối chiếu NSO:** ĐX lệch tối đa **`0,005 tấn/ha`** (chỉ do làm tròn) · `HT + TĐ` gộp lệch tối đa **`0,133%` năng suất**, **`0,043%` diện tích**.
- **Simpson & VIF:** Khử `Tỉnh × Vụ` → **`8/8` biến đảo dấu** (mưa `-0,74 → +0,37, p = 0,0003`) · rút còn **`5` biến** → VIF **`53,47 → 2,72`**.
- **Tuyến B:** `Mean` `0,645 CV / 0,695 Test` · `Median` `0,262 / 0,300` · **`Huber+Trend` #1 CV `0,1771`** (`−72,5%` vs Mean, `−32,5%` vs Median, `−10,9%` vs `FE+Trend 0,1988`) · **`Ridge/Lasso+Trend` Test `0,1369–0,1374`** (`MAPE 2,17%`, $R^2 = 0{,}954$) · `SVR-RBF` học vẹt (`0,078 → 0,3372`).
- **Tuyến A ĐX:** `OLS` sập lên **`0,7180` CV** (Baseline `0,5070`) · **`Huber` #1 CV cả 2 chế độ** (`0,4482` đủ `127` dòng; `0,3519` khi bỏ `2` dòng mất trắng còn `125`).
- **Bến Tre & Độ nhạy:** `5/5` lỗi lớn nhất ở ven biển (`BT 2020: -5,05`, `BT 2016: -4,71`, `CM 2017: -3,12`, `TV: -2,98 / -2,12`) · BT `2020` mưa tiền vụ nhiều hơn `2015` tới **`+44%`** (`717` vs `498 mm`) vẫn sập `5,09 → 0,04` · `OOD 7 dòng` giảm **`23,6%`** lỗi (`0,188 → 0,144`) · bỏ tiểu vùng dùng tháng cố định làm Test MAE tăng **`+25%` đến `+35%`**.

**Mục lục 14 chuỗi hỏi – đáp (từ đầu tới cuối đồ án):**
1. [Đề tài làm gì, có thực tế không?](#vấn-đề-1--đề-tài-làm-gì-có-thực-tế-không-slide-12) *(8 câu)*
2. [Kaggle có chưa, sao phải tự cào? Tách 3 vụ có tự bịa không?](#vấn-đề-2--kaggle-có-chưa-sao-phải-tự-cào-tách-3-vụ-có-tự-bịa-không-slide-3) *(6 câu)*
3. [Ghép từ mấy nguồn? Mỗi nguồn có vấn đề gì?](#vấn-đề-3--ghép-từ-mấy-nguồn-mỗi-nguồn-có-vấn-đề-gì-slide-3) *(11 câu)*
4. [Lịch thời vụ — ngày bắt đầu, kết thúc *(chuỗi gắt nhất!)*](#vấn-đề-4--lịch-thời-vụ--ngày-bắt-đầu-kết-thúc-chuỗi-gắt-nhất) *(14 câu)*
5. [Ghép bảng ra sao, mấy cột, mở 1 dòng lên đọc thử](#vấn-đề-5--ghép-bảng-ra-sao-mấy-cột-mở-1-dòng-lên-đọc-thử) *(6 câu)*
6. [Sao chia làm 2 tập (Tuyến A & Tuyến B)?](#vấn-đề-6--sao-chia-làm-2-tập-tuyến-a--tuyến-b) *(4 câu)*
7. [Data Card, đạo đức & quyền riêng tư](#vấn-đề-7--data-card-đạo-đức--quyền-riêng-tư) *(3 câu)*
8. [Khám phá dữ liệu (EDA) — Tìm ra tri thức gì mới?](#vấn-đề-8--khám-phá-dữ-liệu-eda--tìm-ra-tri-thức-gì-mới-slide-45) *(7 câu)*
9. [Tiền xử lý — Thiếu, ngoại lệ, chọn biến & chuẩn hóa](#vấn-đề-9--tiền-xử-lý--thiếu-ngoại-lệ-chọn-biến--chuẩn-hóa-slide-46) *(12 câu)*
10. [Thiết lập thực nghiệm & chống rò rỉ dữ liệu](#vấn-đề-10--thiết-lập-thực-nghiệm--chống-rò-rỉ-dữ-liệu-slide-6) *(6 câu)*
11. [Kiểm định OLS & So sánh các mô hình](#vấn-đề-11--kiểm-định-ols--so-sánh-các-mô-hình-slide-79) *(13 câu)*
12. [Phân tích lỗi, độ nhạy & hướng phát triển](#vấn-đề-12--phân-tích-lỗi-độ-nhạy--hướng-phát-triển-slide-1011) *(7 câu)*
13. [Thuyết trình 15 phút & Demo Dashboard 2 phút nói gì?](#vấn-đề-13--thuyết-trình-15-phút--demo-dashboard-2-phút-nói-gì-slide-112) *(10 câu)*
14. [Dùng AI, chia việc, chạy lại code & ôn tập 7 ngày](#vấn-đề-14--dùng-ai-chia-việc-chạy-lại-code--ôn-tập-7-ngày) *(6 câu)*

---

## VẤN ĐỀ 1 — Đề tài làm gì, có thực tế không? *(Slide 1–2)*

**1.1. Thầy: Tóm gọn trong 2 câu, đề tài em làm cái gì vậy?**  
🗣️ Dạ thưa thầy, nhóm em gom số liệu lúa và thời tiết của **13 tỉnh Đồng bằng sông Cửu Long trong 10 năm (`2015–2024`)**, rồi dùng **Hồi quy** xem nắng, mưa, độ ẩm, gió và ENSO liên hệ thế nào với năng suất lúa (`tấn/ha`). Ý cốt lõi là kiểm tra xem: *khi biết thêm thời tiết, mô hình có đoán năng suất sát hơn việc chỉ lấy mức trung vị mọi năm của tỉnh đó hay không.*

**1.2. ↳ Tại sao phải tách 3 mùa vụ? Gộp chung cả năm cho khỏe không được hả?**  
🗣️ Dạ không được ạ, vì 3 vụ ở miền Tây thời tiết **ngược nhau hoàn toàn**. Vụ **Đông Xuân** rơi vào mùa khô, năng suất cao nhất nhưng ven biển hay bị mặn; vụ **Hè Thu** đầu mùa mưa, hay dính nắng nóng trên `35°C`; vụ **Thu Đông** mùa mưa lũ, rất sợ gió mạnh làm đổ ngã. Nếu gộp chung cả năm sẽ bị ảo giác ngược đời (*Nghịch lý Simpson* — nhìn tưởng càng mưa lúa càng mất mùa).

**1.3. ↳ Vậy cụ thể em muốn trả lời mấy câu hỏi nghiên cứu?**  
🗣️ Dạ **4 câu** ạ: (1) Mỗi vụ sợ yếu tố thời tiết nào nhất? (2) Trong họ Hồi quy, mô hình nào ổn nhất cả về sai số, tốc độ lẫn độ dễ hiểu? (3) Mô hình đoán sai nặng nhất ở tỉnh nào, năm nào và vì sao? (4) Nếu thử đổi tham số hoặc làm lệch ngày mùa vụ thì kết quả có bị sập không?

**1.4. ↳ Môn này có bao nhiêu bài toán (phân lớp, gom cụm, luật kết hợp…), sao em làm mỗi Hồi quy?**  
🗣️ Dạ theo yêu cầu môn học thì chọn **1 bài toán khớp nhất** rồi đào sâu so sánh nhiều kỹ thuật trên cùng thước đo. Cái tụi em muốn đoán là **năng suất lúa** — là con số thực liên tục (như `7,24 tấn/ha`), nên chuẩn nhất là **Hồi quy**. Thay vì làm mỗi thứ một chút cho loãng, nhóm em so tới **9 họ kỹ thuật Hồi quy** (`21` cấu hình ở Tuyến B, `15` cấu hình ở Tuyến A).

**1.5. ↳ Em chốt biến mục tiêu là năng suất ngay từ đầu luôn hả? Chốt trễ thì sao?**  
🗣️ Dạ bắt buộc phải chốt ngay từ bước 1 ạ. Vì biết đầu ra `y` là năng suất thì mới làm đúng 2 chuyện: chọn bài toán **Hồi quy**, và **cấm tuyệt đối** không bỏ hai cột `diện tích` (`area_ha`) với `sản lượng` (`production_t`) vào đầu vào `X`. Tại vì `Năng suất = Sản lượng ÷ Diện tích`, bỏ vô là máy làm phép chia biết luôn đáp án — bị lỗi gian lận dữ liệu (*Data Leakage*).

**1.6. ↳ Vậy kết quả hồi quy ra rồi, em có khẳng định "mưa gây tăng năng suất" được không?**  
🗣️ Dạ **không dám khẳng định nhân quả tuyệt đối** ạ. Dữ liệu của tụi em là thống kê cấp tỉnh nhìn lại quá khứ, còn thiếu giống lúa, phân bón, độ mặn, nên mọi con số chỉ nói ở mức **mối liên hệ quan sát được** thôi.

**1.7. ↳ Thế nông dân vừa gieo mạ xong, mở app em lên đoán liền năng suất vụ đó được không?**  
🗣️ Dạ **không được** ạ. Tại mô hình cần thời tiết gom của **cả mùa vụ** (từ lúc gieo tới lúc gặt) mới tính được.

**1.8. ↳ Ơ, không đoán lúc mới gieo được thì làm mô hình này để làm gì?**  
🗣️ Dạ dùng được ở **2 lúc** ạ:
- **Gần thu hoạch:** Vừa hết cửa sổ thời tiết là ước tính được ngay mặt bằng năng suất từng tỉnh — **sớm hơn nhiều tháng** so với chờ Niên giám Thống kê xuất bản. Doanh nghiệp thu mua dùng tham khảo để lo kho bãi, lò sấy, xe vận chuyển.
- **Trước vụ (chạy giả định "What-If"):** Tự nhập kịch bản thời tiết (ví dụ *"nếu vụ tới gặp gió bão mạnh thì giảm cỡ bao nhiêu?"*) để khuyến nông tham khảo, và sau vụ thì hậu kiểm xem mất mùa là do thời tiết tại chỗ hay do mặn từ thượng nguồn.  
  *(Code What-If: [build_dashboard.py dòng 34–76](../scripts/build_dashboard.py#L34-L76).)*

---

## VẤN ĐỀ 2 — Kaggle có chưa, sao phải tự cào? Tách 3 vụ có tự bịa không? *(Slide 3)*

**2.1. Thầy: Hiện nay bộ dataset lúa ĐBSCL này có sẵn trên Kaggle chưa, sao em phải cực công tự đi thu thập?**  
🗣️ Dạ thưa thầy, **trên mạng có rồi ạ**, kể cả trên Kaggle có một bộ tên là *Vietnamese Mekong Delta Rice Yield Dataset* (tác giả `locduke2910`), ngoài ra còn mấy bộ 63 tỉnh theo năm. Tụi em có biết nhưng **không lấy làm dữ liệu chính**, vì mấy bộ đó không khớp đúng mục tiêu *"khí tượng theo 3 mùa vụ riêng"* của đề tài.

**2.2. ↳ Khác chỗ nào mà không xài được?**  
🗣️ Dạ bộ 63 tỉnh thì gộp cả năm lại, thiếu gió, độ ẩm với ENSO. Còn bộ `locduke2910` trên Kaggle *(theo mô tả tụi em xem trên trang)* khác bộ em ở **4 điểm chính**:

| So sánh | Bộ Kaggle `locduke2910` *(cần mở trang kiểm tra lại)* | Bộ của nhóm em |
|---|---|---|
| Mùa vụ | **Gộp chung** `Hè Thu – Thu Đông` (y như bảng NSO) | Có **bản tách đủ 3 vụ** (`90` dòng) **lẫn bản gộp 13 tỉnh** (`257` dòng) |
| Cắt khí tượng | Không nói rõ lấy từ ngày nào tới ngày nào, trạm hay lưới | Ghi rõ **ngày đầu – ngày cuối** từng vụ, lấy trung bình theo **diện tích tỉnh** |
| Truy xuất gốc | Không biết lấy từ niên giám nào, trang mấy | Mỗi dòng có **tên file, mã SHA-256 và số trang PDF** |
| Số sơ bộ / chính thức | Không phân biệt | Đã **cập nhật năm `2019` từ sơ bộ sang chính thức**; năm `2024` gắn cờ `preliminary` |

Ngoài ra bộ Kaggle thêm mấy cột trễ (`lag`) của diện tích và năng suất để làm chuỗi thời gian, còn tụi em cấm `area`/`production` để đo **riêng phần đóng góp của khí tượng**.

**2.3. ↳ Khoan! Bộ Kaggle cũng gộp `Hè Thu – Thu Đông` giống NSO, còn em tách ra được 3 vụ — có phải em tự suy luận hay tự chia tỷ lệ ra không?**  
🗣️ Dạ **tuyệt đối không ạ!** Em xin tách rõ hai chuyện kẻo dễ nhầm:
- **Tách năng suất 3 vụ (`yield_t_ha`)** là **số thật 100%**, em đọc trực tiếp từ **Niên giám Thống kê của từng tỉnh** (`An Giang`, `Kiên Giang`, `Cần Thơ`), có lưu file PDF và ghi số trang đàng hoàng — **không suy luận, không chia tỷ lệ**.
- **Phần duy nhất là giả định của nhóm** là **ngày bắt đầu và ngày kết thúc vụ** để làm cái kéo cắt thời tiết ngày NASA thôi ạ.

**2.4. ↳ Nói miệng lấy từ niên giám tỉnh sao thầy tin là khớp với số quốc gia? Em đối chiếu lại với NSO chưa?**  
🗣️ Dạ **em đối chiếu hết cả `30` cặp tỉnh–năm rồi** (`3 tỉnh × 10 năm`):
- Vụ **Đông Xuân:** lệch tối đa chỉ **`0,005 tấn/ha`**.
- Lấy **`Hè Thu + Thu Đông`** của tỉnh gộp lại (trung bình theo diện tích) rồi so với cột gộp của NSO: **năng suất lệch tối đa `0,133%`**, **diện tích lệch tối đa `0,043%`**.  
  Tức là hai nguồn độc lập khớp gần như tuyệt đối ạ.

**2.5. ↳ Sao vụ Đông Xuân vẫn lệch `0,005 tấn/ha` chứ không phải `0` tròn?**  
🗣️ Dạ chỉ do **làm tròn chữ số thập phân** thôi thầy. Niên giám tỉnh ghi `2` số lẻ theo `tạ/ha` (đổi ra tấn là `3` số lẻ, ví dụ `7,238 tấn/ha`), còn NSO quốc gia làm tròn còn `1` số lẻ theo `tạ/ha` (`7,24 tấn/ha`), nên chênh tối đa đúng nửa đơn vị làm tròn là `0,005 tấn/ha` (ví dụ `An Giang 2024`: `7,445` vs `7,44`).

**2.6. ↳ Thế sao trong kho em thấy cào tới cả `1.000` file (hơn `1 GB`) mà cuối cùng chỉ ra vài trăm dòng? Cào thừa à?**  
🗣️ Dạ không phải cào bừa ạ. Tại web thống kê của mấy tỉnh cũ hay đổi tên miền, lỗi SSL, hoặc bỏ số liệu rải rác trong nhiều file PDF khác nhau. Tụi em phải cào rộng có mục tiêu, giữ nguyên `1.000` file gốc (`996` mã `SHA-256` duy nhất) và **ghi sổ luôn cả `480` link bị lỗi/không tải được** (`unavailable_sources.csv`). Làm vậy để chứng minh: *chỉ có 3 tỉnh đủ 10 năm tách 3 vụ là do nhà nước không công bố công khai, chứ không phải tụi em lười tìm.*

---

## VẤN ĐỀ 3 — Ghép từ mấy nguồn? Mỗi nguồn có vấn đề gì? *(Slide 3)*

**3.1. Thầy: Bộ dữ liệu này là ghép từ 3 nguồn lúa, mùa vụ với khí tượng đúng không?**  
🗣️ Dạ nói gọn thì đúng là **3 khối chính** (**Lúa** + **Lịch mùa vụ** + **Khí tượng ngày NASA POWER**), kèm thêm **2 nguồn phụ trợ** để ghép cho đúng là **bản đồ ranh giới tỉnh GADM v4.1** và **chỉ số ENSO (NOAA ONI)**. Lịch mùa vụ không phải số liệu đo đạc, nó chỉ làm "cái kéo" cắt chuỗi khí tượng ngày thành từng vụ.

```mermaid
flowchart LR
  L["1. Lúa (NSO + NGTK tỉnh + báo cáo)"] --> K["Ghép theo: tỉnh × năm thu hoạch × vụ"]
  C["2. Lịch vụ (17 bản ghi / 9 nguồn)"] --> W["Cắt khí tượng ngày theo cửa sổ"]
  N["3. NASA POWER ngày 2014–2024"] --> G["4. Trọng số diện tích (GADM v4.1)"]
  G --> W
  O["5. NOAA ONI (ENSO)"] --> F["Đặc trưng khí tượng của vụ"]
  W --> F
  F --> K
  K --> D["Bảng sạch: 90 / 127 / 130 / 7 / 540 dòng"]
```

**3.2. ↳ Rồi nguồn *Lúa* thu thập có ổn không, gặp rắc rối gì?**  
🗣️ Dạ gặp **5 chuyện** lận thầy:
1. NSO quốc gia **gộp `Hè Thu` với `Thu Đông`** làm 1 cột (nên trong `390` ô lý thuyết chỉ tách được `194` ô, chỉ `3` tỉnh đủ `10` năm).
2. Cà Mau để trống `3` năm Đông Xuân (**`2015, 2016, 2018`**) → tụi em để nguyên, không bịa số.
3. Đơn vị mỗi nơi ghi một kiểu (NSO ghi `nghìn ha, nghìn tấn`, tỉnh ghi `ha, tấn`; PDF dùng dấu `.` hàng nghìn, dấu `,` thập phân) → phải quy hết về `ha`, `tấn`, `tấn/ha`.
4. Xung đột bản **sơ bộ vs chính thức** ở năm `2019` và `2024`.
5. Có `7` dòng NSO lệch công thức `Diện tích × Năng suất` từ `1%–6%`, cao nhất là `Bến Tre 2016/2020` (cái này do làm tròn khi lúa mất trắng, em giải thích kỹ ở Vấn đề 9 ạ).

**3.3. ↳ Chỗ năm `2019` và `2024` sơ bộ – chính thức em xử lý sao?**  
🗣️ Dạ theo thông lệ Niên giám, năm cuối cùng trong sách luôn là số **sơ bộ**. Tụi em đã tải thêm **Niên giám NSO `2021`** để lấy số `2019` chính thức ghi đè lên bản sơ bộ — phát hiện có tới **`25/47` dòng năm `2019` được nhà nước điều chỉnh lại**. Còn năm **`2024`** vì là năm mới nhất chưa có bản chính thức thay thế, nên tụi em gắn cờ `revision_status = preliminary` để ai dùng cũng biết. Thứ tự ưu tiên nguồn là: *NGTK tỉnh chính thức > NGTK NSO chính thức > NGTK sơ bộ > Báo cáo KT-XH năm*.

**3.4. ↳ Qua nguồn *Khí tượng*: NASA POWER có phải số đo từ mấy trạm khí tượng đặt ở miền Tây mình không?**  
🗣️ Dạ **không phải trạm đo trực tiếp** ạ, nó là dữ liệu **tái phân tích lưới vệ tinh + mô hình khí quyển (MERRA-2)** của NASA, tụi em lấy **6 biến ngày** đủ từ `01/01/2014` đến `31/12/2024`: nhiệt độ trung bình (`T2M`), cao nhất (`T2M_MAX`), thấp nhất (`T2M_MIN`), lượng mưa (`PRECTOTCORR`), độ ẩm (`RH2M`) và tốc độ gió 2m (`WS2M`).

**3.5. ↳ Sao không dùng số trạm KTTV Việt Nam cho sát thực tế?**  
🗣️ Dạ số liệu **theo ngày** suốt `10–11` năm (`2014–2024`) của trạm KTTV trên đủ `13` tỉnh không mở công khai miễn phí cho sinh viên ạ. NASA POWER thì miễn phí, chuẩn quốc tế, **đủ `4.018/4.018` ngày không thiếu một ngày nào**, và gọi lại qua API là tái lập được `100%`.

**3.6. ↳ Lưới NASA đó to cỡ nào? Sao em không chấm mỗi tỉnh 1 tọa độ trung tâm rồi tải cho gọn?**  
🗣️ Dạ mỗi ô vuông của nó to tới **`0,5° × 0,625°` (khoảng `55 × 68 km`)**. Lúc đầu tụi em thử chấm `13` điểm tâm tỉnh thì tự phát hiện **2 lỗi nặng**:
- `13` tỉnh bị rớt chung vô chỉ còn **`10` ô**: **`Bến Tre, Trà Vinh, Vĩnh Long`** nằm chung ô `200:458` → thời tiết 3 tỉnh **y chang nhau `100%`**; **`Cần Thơ` và `Hậu Giang`** cũng chung ô `200:457`.
- Tỉnh bự như **`Kiên Giang`** trải dài qua tới **`8` ô vuông**, chấm 1 điểm ven biển thì không đại diện được cho vùng lúa phía trong.

**3.7. ↳ Trùng ô vậy em xử lý kiểu gì?**  
🗣️ Dạ tụi em tải hẳn **lưới `30` ô** phủ trùm ĐBSCL, rồi lấy bản đồ ranh giới tỉnh **GADM v4.1** đè lên: bỏ đi **`9` ô nằm ngoài biển hoặc bên Campuchia**, giữ lại **`21` ô đất liền**. Xong rồi tỉnh nào giao với ô nào bao nhiêu **% diện tích** thì lấy trung bình có trọng số theo đúng tỷ lệ đó (*area-weighted zonal mean*). Nhờ vậy cả **`13/13` tỉnh đều có chuỗi thời tiết ngày riêng biệt** (`52.234` dòng). Thử đối chiếu lại thì *zonal* cũng tốt hơn *1 điểm* (`CV 0,1881` vs `0,1937`).  
*(Code: [verify_geo_grid_mapping.mjs](../scripts/verify_geo_grid_mapping.mjs), [clean_weather_zonal.mjs dòng 60–109](../scripts/clean_weather_zonal.mjs#L60-L109).)*

**3.8. ↳ Cho ví dụ thử 1 tỉnh xem trọng số tính sao?**  
🗣️ Dạ ví dụ **Cần Thơ** giao với **`4` ô lưới** ([weather_grid_province_overlap.csv](../data/catalog/weather_grid_province_overlap.csv)): **`88,2%`** ở ô `200:457`, **`5,9%`** ở ô `201:457`, **`5,3%`** ở ô `200:456` và **`0,7%`** ở ô `201:456`. Muốn tính nhiệt độ Cần Thơ ngày đó thì cứ lấy nhiệt độ từng ô nhân với `%` đó rồi cộng lại. *(Còn tỉnh nhỏ nhất về số ô là **Hậu Giang**, chỉ giao `2` ô lưới.)*

**3.9. ↳ Vậy dữ liệu NASA em tải có thiếu biến nào quan trọng với cây lúa không?**  
🗣️ Dạ **em nhận thẳng là có thiếu bức xạ mặt trời / số giờ nắng** (`ALLSKY_SFC_SW_DWN`). Lý do là lúc đầu biến đó chỉ có ở `10` điểm với lưới thô hơn nữa (`1° × 1°`), `20` ô tải thêm sau này không có biến đó. Để giữ cách tính *zonal* đồng nhất cho cả `13` tỉnh thì tụi em đành bỏ ra và ghi rõ vào mục hạn chế trong `DATA_CARD.md`.

**3.10. ↳ Còn cái `NOAA ONI` là gì, tự nhiên thêm vô làm chi?**  
🗣️ Dạ `ONI` là chỉ số đo **El Niño / La Niña** (chênh lệch nhiệt độ mặt biển Thái Bình Dương, trung bình trượt `3` tháng). Số **dương** là thiên về **El Niño** (dễ khô hạn, thiếu nước đầu nguồn), số **âm** là **La Niña** (mưa nhiều). Tụi em thêm vô vì NASA chỉ nhìn được bầu trời **tại tỉnh**, không thấy được bức tranh hạn hán cả lưu vực sông Mê Kông.

**3.11. ↳ Em lấy ONI của tháng nào? Có sợ lấy nhầm thông tin tương lai không?**  
🗣️ Dạ tụi em cố tình lấy **trước lúc lúa chính vụ / thu hoạch** để không bị lộ tương lai: vụ **Đông Xuân** lấy **tháng 11 năm `t−1`**, vụ **Hè Thu** (và cụm `HT–TĐ`) lấy **tháng 3 năm `t`**, vụ **Thu Đông** lấy **tháng 6 năm `t`**.  
*(Code: [build_clean_datasets.mjs dòng 42–56](../scripts/build_clean_datasets.mjs#L42-L56).)*

---

## VẤN ĐỀ 4 — Lịch thời vụ — ngày bắt đầu, kết thúc *(chuỗi gắt nhất!)*

**4.1. Thầy: Niên giám có sẵn cột tên mùa vụ ("Đông Xuân", "Hè Thu", "Thu Đông") rồi, sao em còn phải bày ra cột ngày bắt đầu với ngày kết thúc?**  
🗣️ Dạ tại Niên giám chỉ ghi chữ `"Đông Xuân 2015"`, còn vệ tinh NASA nó trả thời tiết theo **từng ngày lẻ** (`01/01/2014`, `02/01/2014`…) — NASA đâu biết ngày nào nông dân mình đang trồng lúa. Nên bắt buộc phải có ngày đầu – ngày cuối để **cắt đúng đoạn thời tiết** cây lúa sống ngoài đồng.

**4.2. ↳ Nghiên cứu `2015–2024`, sao em đi tải khí tượng từ đầu năm `2014`?**  
🗣️ Dạ vì vụ **Đông Xuân `2015`** gieo từ **cuối tháng 10–11 năm `2014`** (vắt qua `2` năm dương lịch). Đã vậy em còn tính **tổng mưa `90` ngày trước khi gieo** để đo lượng nước ngọt tích trữ đầu vụ, nên phải lùi tiếp về tận **tháng 7–8 năm `2014`**. Tải tròn từ `01/01/2014` cho sạch đẹp ạ.  
*(Code: [build_clean_datasets.mjs dòng 95–102](../scripts/build_clean_datasets.mjs#L95-L102).)*

**4.3. ↳ Vậy ngày bắt đầu – kết thúc của từng vụ em lấy ở đâu?**  
🗣️ Dạ em nói thẳng là **nhóm chưa tìm được bảng ngày gieo–gặt thực tế cho từng tỉnh, từng năm suốt `2015–2024`** (`SAGE` thì quá cũ và không tách Thu Đông; `RiceAtlas` bị vướng form guestbook; PDF lịch Bạc Liêu tải về bị trắng).  
Thay vào đó, tụi em trích nguyên văn **`17` bản ghi từ `9` nguồn công khai** ([season_calendar_raw.csv](../data/raw/season_calendar_raw.csv) — gồm khung thời vụ của Cục Trồng trọt trên Khuyến nông QG, báo cáo sơ kết ĐX `2014–15`, `2018–19`, chỉ đạo HT `2019/2020`, cổng Vĩnh Long, Cục Thống kê Cà Mau) cộng với thời gian sinh trưởng **`100–105` ngày** của giống lúa ngắn ngày (`BL9`), rồi **nhóm tự chọn ra khung ngày tham chiếu** (`107–124` ngày cho vụ đơn; `190–215` ngày cho cụm `HT–TĐ`).

**4.4. ↳ À, tức là em chia vùng, ghép với mùa vụ rồi *nội suy* ra ngày bắt đầu – kết thúc đúng không?**  
🗣️ Dạ **không phải nội suy** ạ — nói nội suy là không đúng, vì mình không có các mốc ngày thực tế ở hai đầu để tính toán ở giữa. Đúng bản chất là tụi em **gán một khung ngày cố định theo `3` tiểu vùng sinh thái**, rồi áp giống nhau cho cả `10` năm `2015–2024`.  
*(Code: [clean_season_calendar.mjs dòng 19–58](../scripts/clean_season_calendar.mjs#L19-L58).)*

**4.5. ↳ Em chia 3 tiểu vùng đó gồm tỉnh nào, ngày nào tới ngày nào?**  
🗣️ Dạ:
- **Thượng nguồn phù sa 3 vụ** (`An Giang, Đồng Tháp, Cần Thơ, Kiên Giang`): ĐX `15/11–15/03` · HT `15/04–31/07` · TĐ `25/07–15/11`.
- **Vùng giữa Nam QL1** (`Vĩnh Long, Tiền Giang, Hậu Giang, Sóc Trăng, Long An`): ĐX `10/11–10/03` · HT `01/05–15/08` · TĐ `01/08–20/11`.
- **Ven biển nhạy mặn** (`Bến Tre, Trà Vinh, Bạc Liêu, Cà Mau`): ĐX `25/10–25/02` *(gieo sớm né mặn)* · HT `15/05–31/08` *(đợi mưa rửa mặn)* · TĐ `01/08–20/11`.

**4.6. ↳ Bắt bẻ nè: Kiên Giang có vùng ven biển lúa–tôm (An Biên, An Minh), sao em xếp chung vô "thượng nguồn"?**  
🗣️ Dạ điểm này em xin nhận là **hạn chế do dữ liệu chỉ có ở cấp tỉnh**. Kiên Giang có nhiều vùng sinh thái trong cùng 1 tỉnh, tụi em xếp vào nhóm thượng nguồn dựa theo vùng trồng lúa `3` vụ chủ lực là Tứ giác Long Xuyên.

**4.7. ↳ Thế cái nhãn `B_official_subregional_framework` trong bảng là do Bộ NN&PTNT chứng nhận hả?**  
🗣️ Dạ **không phải** ạ, đó chỉ là **tên mã nội bộ nhóm tự đặt trong code** để nhắc mình đây là *"khung tham chiếu tiểu vùng mức B (dựa trên văn bản hướng dẫn), chứ không phải ngày đo thực địa mức A"*.

**4.8. ↳ Áp khung cố định cho cả 10 năm như vậy, theo em mỗi dòng *lệch khoảng bao nhiêu ngày* so với ngoài đời?**  
🗣️ Dạ không biết con số chính xác từng dòng vì thiếu ngày thực tế để đối chiếu. Nhưng em có so thử cửa sổ thượng nguồn với **khung khuyến nghị chính thức** trong văn bản:
- **Đông Xuân:** em chọn `15/11–15/03`, còn văn bản cho gieo từ `10/11–30/12` (thượng lưu 2014–15 là `11/12–31/12`) → khung em nằm ở **đầu sớm**, có thể lệch **`10–46` ngày**.
- **Hè Thu:** em chọn `15/04–31/07`, văn bản là `15/04–15/05` → bình thường lệch **`0–30` ngày**; **riêng năm `2020`** thượng nguồn gieo sớm từ tháng `2–4` nên có thể lệch **`1–2` tháng**.
- **Thu Đông:** em chọn `25/07–15/11`, văn bản là `20/07–20/08` → lệch khoảng **`0–26` ngày**.

Nói chung khung gieo của nhà nước vốn đã rộng `30–50` ngày rồi, nên độ lệch thường rơi vào khoảng **`0–30` ngày**, có năm đặc biệt hơn `1` tháng.

**4.9. ↳ Lệch cả tháng vậy *có ảnh hưởng tới kết quả nghiên cứu không*?**  
🗣️ Dạ phải tách làm **2 ý** ạ:
- **Kết luận khoa học chính thì KHÔNG đổi:** mưa trong cùng tỉnh–vụ vẫn có lợi cho năng suất (*Nghịch lý Simpson* giữ nguyên), và mô hình `Huber+Trend` vẫn thắng cả mốc trung vị lẫn mô hình không dùng khí tượng trên CV.
- **Còn độ lớn sai số trên tập Test thì CÓ đổi** khi lệch quá `±10` ngày (sai số tăng khoảng `23–35%`), và biến khô nóng `VPD` cũng bị yếu đi rõ nếu dời xa `±30` ngày.

**4.10. ↳ Nói miệng sao biết, *em có chạy thử chưa*? Biểu đồ nào chỉ ra?**  
🗣️ Dạ trong báo cáo gốc tụi em đã chạy **thử độ nhạy `±10` và `±15` ngày** (gồm `6` kịch bản × `90` dòng Tuyến B = `540` dòng, vẽ ở **[Hình 04](../results/figures/04_sensitivity_calendar_and_spatial.png)**). Cứ dời cả hai đầu cửa sổ đi `-15, -10, +10, +15` ngày, tính lại thời tiết, chọn lại tham số và huấn luyện lại mô hình. Kết quả: `Ridge+Trend` vẫn giữ `Test MAE = 0,1369–0,1683`, thấp hơn hẳn `Baseline_Median` (`0,3002`); còn `Huber` (bản không xu hướng năm) giữ ưu thế trên CV (`0,1855–0,1924 < 0,2624`), trên Test ngang Baseline (`0,2953–0,3022`).  
*(Code: [run_eda_and_modeling.py dòng 808–825](../scripts/run_eda_and_modeling.py#L808-L825).)*

**4.11. ↳ Dời `±15` ngày còn ít quá! Với lại ngoài đời năm nay gieo sớm, năm sau gieo trễ chứ đâu phải cả 90 dòng cùng dời đều một lượt. Em có code chạy lệch kiểu đó so `2` cách luôn không?**  
🗣️ Dạ **có luôn ạ!** Nhóm em đã viết riêng script [experiment_calendar_robustness.py](../scripts/experiment_calendar_robustness.py) (chạy lệnh `python scripts/experiment_calendar_robustness.py`, mất khoảng `5` phút, ra **[Hình 09](../results/figures/09_calendar_robustness_extended.png)**). Nó lấy **nguyên văn** hàm mô hình của pipeline chính, tự kiểm tại lịch gốc khớp file sạch (sai lệch `< 0,01`), rồi thử **`14` kịch bản**:
- **(A) Dịch đều** rộng ra tới **`±30` ngày** (`-30, -20, -15, -10, -5, 0, +5, +10, +15, +20, +30`).
- **(B) Lệch ngẫu nhiên từng dòng** (mỗi tỉnh–năm–vụ xê dịch một kiểu khác nhau) trong `±15` ngày và `±30` ngày, mỗi mức lặp **`10` lần** lấy trung bình.
- **(C) Bỏ luôn khung tiểu vùng**, cắt thô theo **tháng cố định** (ĐX `01/12–31/03`, HT `01/05–31/08`, TĐ `01/09–30/11`).
- **(D) Mô hình không dùng khí tượng** (`FE+Trend`) để làm chuẩn so sánh.

**4.12. ↳ Rồi kết quả `14` kịch bản đó ra sao?**  
🗣️ Dạ thầy xem bảng tóm tắt này (`MAE`, đơn vị `tấn/ha`, file `results/metrics/calendar_robustness_extended.csv`):

| Kịch bản | `Ridge+Trend` CV | `Ridge+Trend` Test | `Huber+Trend` CV | `Huber+Trend` Test | `r` mưa nội nhóm |
|---|---:|---:|---:|---:|---:|
| **Lịch gốc** | 0,1882 | **0,1369** | 0,1771 | **0,1447** | `+0,37` |
| Lệch ngẫu nhiên `±15` (TB 10 lần) | 0,1923 | 0,1431 | 0,1770 | 0,1628 | `+0,35` |
| Lệch ngẫu nhiên `±30` (TB 10 lần) | 0,1976 | 0,1531 | 0,1805 | 0,1655 | `+0,33` |
| Dịch đều `-30` / `+30` | 0,2027 / 0,2017 | 0,1668 / 0,1762 | 0,1951 / 0,1718 | 0,1588 / 0,1910 | `+0,37` / `+0,34` |
| **Tháng cố định (bỏ tiểu vùng)** | 0,2079 | **0,1708** | 0,1816 | **0,1955** | `+0,30` |
| Không khí tượng (`FE+Trend`) | 0,1988 | 0,1335 | 0,1988 | 0,1335 | — |
| `Baseline_Median` | 0,2624 | 0,3002 | 0,2624 | 0,3002 | — |

- Trong **`14/14` kịch bản**, mưa vẫn tương quan **dương** (`+0,30 → +0,40`) và `Huber+Trend` vẫn giữ CV (`0,1718–0,1951`) thấp hơn cả `FE+Trend` (`0,1988`) lẫn `Baseline` (`0,2624`).
- Khi dịch `±10` ngày, tổng mưa vẫn khớp lịch gốc `r ≥ 0,98`; dịch `±30` ngày thì mưa còn `r = 0,86–0,94`, còn `VPD` tụt mạnh hơn (`r = 0,72–0,76`, tương quan nội nhóm với năng suất rơi từ `-0,16 → -0,04` ở `+30` ngày).

**4.13. ↳ Ơ khoan! Nghe nãy giờ nếu kết luận không đổi, vậy em thêm `2` cột ngày bắt đầu – kết thúc vô bảng có *thừa* không?**  
🗣️ Dạ **không thừa chút nào** ạ, vì **3 lý do**:
1. Hai cột ngày đó **không hề bỏ vào mô hình để chạy hồi quy**. Nó là cột ghi chú bắt buộc để cắt chuỗi khí tượng ngày — không có nó thì không tính được "tổng mưa vụ này bao nhiêu mm", và giữ lại để thầy kiểm tra, tính lại được.
2. **Sai số thực tế CÓ tăng mạnh nếu lịch tệ:** bỏ khung tiểu vùng quay về tháng cố định là Test MAE tăng **`+25%`** với `Ridge+Trend` (`0,1369 → 0,1708`) và **`+35%`** với `Huber+Trend` (`0,1447 → 0,1955`). Tức là mô hình chỉ *chịu đựng được* sai số cỡ `±10–15` ngày, chứ lịch không hề thừa.
3. Kết luận chính không bị sập khi dịch lịch chính là điều **mình mong đợi** khi test độ nhạy — chứng minh bài em không phải "ăn may" đúng một mốc ngày duy nhất.

**4.14. ↳ Vậy chính cái thí nghiệm lệch lịch em vừa khen có điểm yếu nào không?**  
🗣️ Dạ em tự thấy có **3 điểm yếu** ạ:
1. Chỉ chạy trên `3` tỉnh Tuyến B, mà cả `3` tỉnh này **cùng 1 tiểu vùng thượng nguồn**, nên chưa kiểm được ranh giới chia giữa `3` tiểu vùng.
2. Chỉ **dời vị trí** qua lại, chứ chưa thử **co giãn độ dài** cửa sổ (`108–121` ngày so với `100–105` ngày sinh trưởng của lúa).
3. Ở mỗi kịch bản mô hình đều được chọn lại siêu tham số tốt nhất trên CV, nên một phần nhiễu lịch đã bị siêu tham số hấp thụ bớt.

---

## VẤN ĐỀ 5 — Ghép bảng ra sao, mấy cột, mở 1 dòng lên đọc thử

**5.1. Thầy: Em ghép bảng Lúa, Lịch, Khí tượng với ONI bằng cột nào? Ghép mỗi `Mã tỉnh` được không?**  
🗣️ Dạ ghép mỗi `Mã tỉnh` là bị trộn tùm lum các năm với các vụ liền ạ. Em ghép **3 bước**:
1. Ghép `Lúa` với `Lịch thời vụ` theo **bộ 3 khóa `(province_id, harvest_year, season)`** (nhớ `harvest_year` là **năm thu hoạch**) → lấy ra ngày đầu và ngày cuối.
2. Qua bảng `Khí tượng ngày`, lọc đúng `province_id` và **tất cả các ngày nằm trong `[window_start_date, window_end_date]`** rồi tính gom lại.
3. Ghép thêm `oni_pre_season` theo `(harvest_year, season)`.  
*(Code: [build_clean_datasets.mjs dòng 165–209](../scripts/build_clean_datasets.mjs#L165-L209).)*

**5.2. ↳ Một vụ hơn `100` ngày thời tiết, em gom kiểu gì để thành đúng `1` dòng?**  
🗣️ Dạ tùy ý nghĩa vật lý của biến ạ:
- **Lấy trung bình:** nhiệt độ TB (`t2m_mean_c`), nhiệt cao nhất TB (`t2m_max_mean_c`), thấp nhất TB (`t2m_min_mean_c`), độ ẩm (`rh2m_mean_pct`), gió (`ws2m_mean_ms`), `vpd_mean_kpa`, mưa TB ngày (`precip_mean_mm_day`).
- **Lấy lớn nhất (`MAX`):** đỉnh nóng gắt nhất cả vụ (`t2m_max_peak_c`).
- **Lấy tổng (`SUM`):** tổng mưa cả vụ (`precip_total_mm`) và tổng mưa **`90` ngày trước khi vào vụ** (`pre_season_rain_90d_mm`).
- **Đếm số ngày:** ngày nóng `> 35°C`, ngày khô `< 1 mm` (và `< 2 mm`), chuỗi ngày khô liên tiếp dài nhất, ngày mưa to `≥ 20 mm`.  
*(Code: [build_clean_datasets.mjs dòng 88–152](../scripts/build_clean_datasets.mjs#L88-L152).)*

**5.3. ↳ `VPD` là cái gì? Nói sao cho người không học khí tượng cũng hiểu?**  
🗣️ Dạ cứ hình dung `VPD` là **"độ khát nước của không khí"** ạ. Trời vừa nóng vừa hanh khô thì không khí "hút" hơi nước từ lá lúa càng mạnh → `VPD` cao (lúa dễ mất nước, héo). Trời mát hoặc ẩm → `VPD` thấp. Nó gộp cả nhiệt độ `T` lẫn độ ẩm `RH` bằng công thức Magnus–Tetens (chuẩn FAO-56):
$$e_s = 0{,}6108 \cdot \exp\!\left(\frac{17{,}27\,T}{T + 237{,}3}\right), \qquad \text{VPD} = \max\!\left(0,\; e_s \cdot \left(1 - \frac{RH}{100}\right)\right)$$

**5.4. ↳ Ngay lúc ghép bảng xong này, em đã chuẩn hóa `Z-score` chưa?**  
🗣️ Dạ **chưa** ạ! Bước này mới **đổi đơn vị đo** (`nghìn ha → ha`, `tạ/ha ÷ 10 → tấn/ha`). Còn chuẩn hóa `Z-score` bắt buộc phải để sau khi chia `Train/Test` mới làm, kẻo bị lộ thông tin tương lai.

**5.5. ↳ Cuối cùng trong `data/processed/` có mấy file, mỗi file mấy thuộc tính? Em bỏ hết vô mô hình à?**  
🗣️ Dạ có **5 file sạch**: Tuyến B (`90` dòng), Tuyến A ĐX (`127`), Tuyến A `HT–TĐ` (`130`), ngoại kiểm OOD (`7`) — mỗi file **`42` cột**; thêm file độ nhạy (`540` dòng, **`43` cột** vì có thêm tên kịch bản).  
**Nhưng tuyệt đối không bỏ hết `42` cột vào mô hình** — chia ra làm 6 nhóm:
- **`8` cột định danh / chia tập:** `dataset_tier, province_id, province, ecological_subregion, harvest_year, season, season_scope, time_split`.
- **`1` cột mục tiêu (`y`):** `yield_t_ha`.
- **`2` cột bị cấm làm đầu vào:** `area_ha, production_t` *(chống rò rỉ)*.
- **`8` cột ghi chú lịch & không gian:** `spatial_method, calendar_tier, calendar_shift_days, window_start_date, window_end_date, cross_calendar_year, window_days, grid_cells_used`.
- **`16` cột khí tượng & ENSO:** `14` biến `ALL_WEATHER_RAW` (đã gồm `vpd`, `pre_season_rain_90d`, `oni`) + `precip_mean_mm_day` + `dry_days_lt2mm`.
- **`7` cột truy xuất nguồn & kiểm toán:** `revision_status, source_tier, formula_check_status, domain_outlier_flag, source_file, source_sha256, source_locator`.

  → **Vào mô hình thật chỉ có `5` biến khí tượng** (đã trừ trung vị theo `Tỉnh × Vụ`) **+ `year_z` (xu hướng năm)**.

**5.6. ↳ Mở code lên xem thử `1` dòng đi, rồi đọc từng con số thầy nghe!**  
Chạy `3` dòng lệnh này ở terminal `d:\mekong-rice-yield-analysis`:
```python
import pandas as pd
df = pd.read_csv('data/processed/tier1_core_3seasons_model_ready.csv')
print(df.shape); print(df.iloc[0].to_string())
```
🗣️ Đọc nhanh dòng `0` (`Kiên Giang · dong_xuan · 2015`):
- Vụ **Đông Xuân thu hoạch `2015`** (gieo cuối `2014`) ở **Kiên Giang**, thuộc tập `train`.
- `yield_t_ha = 7,238`: năng suất `72,38 tạ/ha ÷ 10` — đây là **`y` cần đoán**.
- `area_ha = 307.344`, `production_t = 2.224.468`: nhân thử `307.344 × 7,238 ≈ 2,2245 triệu tấn` → khớp (`pass`), chỉ để kiểm toán chứ **cấm đưa vào mô hình**.
- `2014-11-15 → 2015-03-15` (`121 ngày`, `cross_calendar_year = True`): cửa sổ vắt qua `2` năm dương lịch.
- `grid_cells_used = 8`: trung bình có trọng số từ `8` ô lưới NASA phủ Kiên Giang.
- `precip_total_mm = 113,46`, `dry_days_lt1mm = 101`, `max_consecutive_dry_days = 43`: đúng kiểu mùa khô, `101/121` ngày không mưa, khô liên tục dài nhất `43` ngày.
- `t2m_max_peak_c = 37,146`, `hot_days_gt35c = 24`: nóng đỉnh `37,1°C`, có `24` ngày `> 35°C`.
- `vpd_mean_kpa = 1,0153`: độ "khát nước" trung bình của không khí.
- `pre_season_rain_90d_mm = 558,92`: nước mưa tích trữ trong `90` ngày trước khi gieo.
- `oni_pre_season = 0,7`: chỉ số ENSO tháng `11/2014`, dương → hơi thiên về El Niño.
- `source_locator = pdf_pages:345/346/347`: mở `kien_giang_yearbook_2024.pdf` trang `345–347` là kiểm ra ngay dòng này.

---

## VẤN ĐỀ 6 — Sao chia làm 2 tập (Tuyến A & Tuyến B)?

**6.1. Thầy: Đề tài đăng ký `13 tỉnh × 10 năm × 3 vụ = 390 dòng`, sao giờ em chia làm 2 tập? Bị thiếu dữ liệu à?**  
🗣️ Dạ `390` là **số ô tối đa trên lý thuyết**, chứ thực tế không có sẵn đủ như vậy. Cục Thống kê Quốc gia (NSO) cho đủ `13` tỉnh nhưng **gộp chung `Hè Thu` và `Thu Đông`** làm `1` cột; còn Niên giám cấp tỉnh thì tách đủ `3` vụ nhưng chỉ `3` tỉnh mở công khai đủ `10` năm (`An Giang`, `Kiên Giang`, `Cần Thơ` — mà riêng `3` tỉnh này đã chiếm **`40,5%` sản lượng lúa cả ĐBSCL**). Không thể vừa đủ `13` tỉnh vừa tách `3` vụ nếu không bịa số, nên tụi em chạy **2 tuyến song hành**, đúng phương án dự phòng đã ghi trong phiếu đăng ký `DeTaiPTDL.pdf`.

**6.2. ↳ Sao không lấy cột gộp `Hè Thu – Thu Đông` của NSO chia đôi hay chia theo tỷ lệ cho đủ `390` dòng?**  
🗣️ Dạ làm vậy là **tự chế đáp án `y` (`target fabrication`)** mất rồi thầy. `Hè Thu` (nóng khô đầu mùa mưa) với `Thu Đông` (mưa lũ, gió bão) khác hẳn nhau. Nếu em tự đặt tỷ lệ để tách, lát nữa mô hình nó chỉ học lại đúng công thức chia của em chứ không học tự nhiên.

**6.3. ↳ Chia `2` tập mà tập nào em cũng chạy Hồi quy — vậy mỗi tập có nhiệm vụ gì khác nhau không?**  
🗣️ Dạ **khác hẳn nhau** ạ, tùy đúng đặc điểm của từng tập:
- **Tuyến B (`90` dòng — `3` tỉnh, tách đủ `3` vụ, `0` ngoại lệ $3\sigma$):** Trả lời *"thời tiết tác động **từng vụ** khác nhau sao?"* → dùng để bóc **Nghịch lý Simpson**, tìm nút thắt từng vụ, so kỹ **`21` cấu hình mô hình**, chạy độ nhạy $\alpha$/lịch thời vụ, và test **OOD `7` dòng**.
- **Tuyến A (`127` ĐX + `130` cụm HT–TĐ — đủ `13` tỉnh, có sốc mặn ven biển):** Trả lời *"toàn vùng thế nào, **ven biển** khác gì thượng nguồn?"* → dùng để bắt **ngoại lệ $3\sigma$ hạn mặn**, chạy **Dual-Regime (`127` vs `125`)**, chạy **LOYO `10` năm** tìm biến bỏ sót mặn, test chuyển giao sang `10` tỉnh, và so **El Niño `2016 vs 2024`**.  
*(Code: [clean_rice_data.mjs dòng 5–75](../scripts/clean_rice_data.mjs#L5-L75).)*

**6.4. ↳ Cách chia `2` tập này có nhược điểm gì không?**  
🗣️ Dạ có **4 điểm yếu** tụi em nhận thẳng:
1. Tuyến B toàn tỉnh thượng nguồn nên **không đại diện cho vùng ven biển**.
2. Hai tuyến **trùng nhau `30` dòng Đông Xuân** của `3` tỉnh lõi → không phải hai tập độc lập hoàn toàn.
3. Cụm `HT–TĐ` gộp (`130` dòng) trộn `2` chế độ thời tiết trong một cửa sổ dài `190–215` ngày.
4. Cỡ mẫu nhỏ: Tuyến B chỉ `54 train / 18 val / 18 test`; Tuyến A ĐX là `75 / 26 / 26`.

---

## VẤN ĐỀ 7 — Data Card, đạo đức & quyền riêng tư

**7.1. Thầy: Data Card của nhóm gồm mấy phần?**  
🗣️ Dạ tụi em viết riêng trong [DATA_CARD.md](../docs/DATA_CARD.md), đủ **5 phần**: (1) Tổng quan `5` bảng dữ liệu; (2) **`6` nguồn gốc & giấy phép mở** (NSO, NGTK tỉnh, NASA POWER, GADM v4.1, NOAA PSL, và khung lịch `17` bản ghi/`9` nguồn có tham khảo RiceAtlas); (3) Mô tả các nhóm biến & cờ kiểm toán (`SHA-256`); (4) **`6` hạn chế đã biết**; (5) Đạo đức, quyền riêng tư & khuyến nghị sử dụng.

**7.2. ↳ Em tự nhận trong Data Card có `6` hạn chế nào?**  
🗣️ Dạ: (1) Trống thật `3` năm ĐX Cà Mau (`2015, 2016, 2018`); (2) Có ngoại lệ thiên tai hạn mặn (`Bến Tre 2016/2020`, `Cà Mau 2017`); (3) Số liệu `2024` là **sơ bộ**; (4) Thiếu biến bức xạ/giờ nắng, độ mặn `g/l`, lưu lượng Mê Kông, giống, phân bón, vận hành cống; (5) Cỡ mẫu cấp tỉnh nhỏ và mang tính hồi cứu; (6) Khung lịch thời vụ cố định theo `3` tiểu vùng.

**7.3. ↳ Dữ liệu này có rủi ro quyền riêng tư hay đạo đức gì không?**  
🗣️ Dạ về **quyền riêng tư thì hoàn toàn sạch (`0 PII`)**, vì toàn số tổng hợp cấp tỉnh và ảnh lưới vệ tinh, không có tên tuổi hay ruộng của bất kỳ hộ dân nào.  
Còn về **đạo đức sử dụng**, có `2` cảnh báo: một là **không dính ngụy biện sinh thái** (đừng lấy con số bình quân cả tỉnh rồi phán năng suất của một nhà nông cụ thể); hai là chỉ dùng **tham khảo học thuật**, tuyệt đối **không thay thế** bản tin cảnh báo mặn / lịch xuống giống chính thức của Sở NN&PTNT, và không đem đi định giá bảo hiểm hay đầu cơ.

---

## VẤN ĐỀ 8 — Khám phá dữ liệu (EDA) — Tìm ra tri thức gì mới? *(Slide 4–5)*

**8.1. Thầy: Nhìn sơ qua biểu đồ phân bố ([Hình 01](../results/figures/01_eda_yield_by_season_and_province.png)), năng suất `3` vụ và `13` tỉnh khác nhau sao?**  
🗣️ Dạ `3` vụ xếp bậc rất rõ (Tuyến B): **Đông Xuân** cao nhất (trung vị **`7,33`**, TB `7,22 tấn/ha`) **> Hè Thu** (trung vị **`5,69`**, TB `5,69`) **> Thu Đông** (trung vị **`5,51`**, TB `5,47`). Hay ở chỗ **Thu Đông tăng nhanh nhất** (`+0,078 tấn/ha/năm`, từ TB `5,20` năm `2015` lên `5,81` năm `2024`), kéo sát lại gần Hè Thu. Còn nhìn `13` tỉnh ĐX thì thượng nguồn & vùng giữa đều đặn quanh `6,6–7,5 tấn/ha`, riêng ven biển (`Bến Tre, Trà Vinh, Cà Mau`) có mấy năm rớt thẳng đứng vì mặn.

**8.2. ↳ Khám phá ra tri thức gì ấn tượng nhất trong EDA? Nói thầy nghe *Nghịch lý Simpson* là gì?**  
🗣️ Dạ dễ hiểu lắm thầy ([Hình 02](../results/figures/02_eda_collinearity_and_within_corr.png)): nếu gom chung cả `90` dòng (`3` vụ) rồi tính tương quan thô với năng suất, nó ra kết quả **ngược đời**: **càng mưa nhiều năng suất càng giảm (`r = -0,738`)**, còn **càng nhiều ngày khô (`+0,881`) và ngày nóng `> 35°C` (`+0,475`) năng suất lại càng cao** — nghe như lúa càng hạn nóng càng tốt vậy!

**8.3. ↳ Ủa sao lại ngược đời vậy?**  
🗣️ Dạ vì bị yếu tố **mùa vụ đánh lừa**. Vụ **Đông Xuân** năng suất cao nhất (`~7,3 tấn/ha`) lại **tình cờ rơi đúng mùa khô**; còn **Hè Thu – Thu Đông** năng suất thấp hơn (`~5,5–5,7`) lại **rơi vào mùa mưa**. Nên khi gộp chung, đường nối từ nhóm mưa–thấp lên nhóm khô–cao bị dốc ngược, chứ không phải cây lúa thích khô hạn.

**8.4. ↳ Vậy em xử lý ảo giác đó sao?**  
🗣️ Dạ tụi em **so trong nội bộ từng cặp `Tỉnh × Vụ`** (trừ đi mức trung bình/trung vị riêng của tỉnh–vụ đó). Lập tức **cả `8/8` biến khí tượng lật ngược dấu hết trơn**: tổng mưa đổi thành **dương (`+0,369, p = 0,0003`)**, mưa lớn `≥ 20 mm` thành **dương (`+0,381, p = 0,0002`)**, còn khô nóng quay về **âm** — đúng sinh học cây lúa.

**8.5. ↳ Lỡ lịch thời vụ bị lệch thì Nghịch lý Simpson có biến mất không?**  
🗣️ Dạ **không** ạ. Trong thí nghiệm `14` kịch bản lệch lịch tới `±30` ngày và lệch ngẫu nhiên ở [Vấn đề 4](#vấn-đề-4--lịch-thời-vụ--ngày-bắt-đầu-kết-thúc-chuỗi-gắt-nhất), tương quan mưa trong nội bộ tỉnh–vụ vẫn giữ **dương `14/14` lần** (`+0,30` đến `+0,40`).

**8.6. ↳ Tách riêng từng vụ ra rồi thì mỗi vụ sợ thời tiết nào nhất?**  
🗣️ Dạ mỗi vụ có một điểm yếu riêng *(lưu ý mỗi vụ chỉ `n = 30` nên là tương quan mô tả, chưa phải nhân quả)*:
- **Đông Xuân:** cần **mưa `90` ngày trước vụ (`+0,41`)** để trữ nước ngọt, và ngại **El Niño (`-0,20`)**.
- **Hè Thu:** sợ **khô hạn, nắng nóng** (`Mưa +0,54`, `Ngày khô -0,51`, `VPD -0,42`).
- **Thu Đông:** sợ nhất **gió 2m (`-0,61`)** vì mưa bão cuối vụ hay làm sập/đổ ngã lúa (kèm `VPD -0,56`).

**8.7. ↳ Ngoài Simpson với điểm yếu từng vụ, còn khám phá ra gì mới nữa không?**  
🗣️ Dạ thêm **3 phát hiện** nữa ạ: (1) **Xu hướng công nghệ tăng theo năm mới là động lực chính**, khí tượng chỉ là phần dao động quanh xu hướng (`Thu Đông` đang rút ngắn khoảng cách với `Hè Thu`); (2) **Mất mùa ven biển không thể đoán chỉ bằng mưa tại tỉnh** (nghịch lý mưa Bến Tre `2015 vs 2020`); (3) **Hệ số thời tiết không dùng chung từ vùng này sang vùng khác được** (đem hệ số `3` tỉnh thượng nguồn đoán `10` tỉnh còn lại thì sai `0,460`, tệ hơn lấy trung vị của chính tỉnh đó `0,285`).

---

## VẤN ĐỀ 9 — Tiền xử lý — Thiếu, ngoại lệ, chọn biến & chuẩn hóa *(Slide 4–6)*

**9.1. Thầy: Em ghi dữ liệu thiếu `0%` — là không thiếu thật hay em lén điền số trung bình vô rồi?**  
🗣️ Dạ **không điền hay bịa bất kỳ một ô nào** ạ. Cả `5` file sạch có `0` ô trống (`cleaning_verification_report.json = PASS`), chuỗi khí tượng NASA cũng đủ tròn `4.018/4.018` ngày.

**9.2. ↳ Thế sao Tuyến A Đông Xuân chỉ có `127/130` dòng? Thiếu `3` dòng nào, sao không điền `0` hay nội suy?**  
🗣️ Dạ thiếu `3` năm của **Cà Mau: `2015, 2016, 2018`** *(em đã mở ảnh PDF NSO trang `525/527/529` kiểm trực tiếp, thấy nguồn để trống; còn năm `2020` có số `5,78 tấn/ha`)*. Tụi em **không điền `0`** vì "không ghi nhận/không gieo" khác với "gieo rồi mất trắng", và cũng **không nội suy** để khỏi tự chế đáp án `y`.

**9.3. ↳ Còn ngoại lệ (`outlier`) em tìm bằng cách nào, ra mấy điểm?**  
🗣️ Dạ tụi em dùng quy tắc **`3σ` (`|z| > 3`)** ([run_eda_and_modeling.py dòng 505–523](../scripts/run_eda_and_modeling.py#L505-L523)). Tuyến B có **`0`** ngoại lệ. Tuyến A bắt trúng **`4`** điểm, toàn ở ven biển:
- `Bến Tre ĐX 2016`: **`0,05 tấn/ha`** (`z = -5,49`)
- `Bến Tre ĐX 2020`: **`0,04 tấn/ha`** (`z = -5,50`)
- `Cà Mau ĐX 2017`: **`3,00 tấn/ha`** (`z = -3,03`)
- `Bến Tre HT–TĐ 2020`: **`3,47 tấn/ha`** (`z = -3,42`)

**9.4. ↳ Năng suất Bến Tre rớt còn `0,04–0,05 tấn/ha`, lại lệch công thức `Diện tích × Năng suất` tới `6%` — coi chừng em trích PDF nhầm đó!**  
🗣️ Dạ tụi em nghi vậy nên đã **soi thẳng lại file PDF gốc** rồi thầy. Không nhầm đâu ạ:
1. `2015–2016` và `2019–2020` là hai trận **hạn mặn lịch sử** làm lúa Đông Xuân Bến Tre mất trắng (tính trên diện tích gieo trồng chỉ còn `0,4–0,5 tạ/ha`).
2. Còn chuyện lệch `5,63%–6,00%` là **do làm tròn**: NSO làm tròn sản lượng tới `0,1 nghìn tấn`; khi sản lượng cả tỉnh rớt xuống chỉ còn `0,2–0,8 nghìn tấn`, sai số làm tròn tự nhiên đã nhảy lên `6%–25%` rồi. Nên tụi em kiểm tra theo **biên làm tròn tuyệt đối** chứ không lọc mù theo ngưỡng `1%`.

**9.5. ↳ Biết là thật rồi, sao em không xóa `2` dòng Bến Tre đó đi cho mô hình với $R^2$ đẹp hơn?**  
🗣️ Dạ **xóa thiên tai thật để làm đẹp số là vi phạm đạo đức phân tích dữ liệu**, với lại xóa mất thì mô hình tưởng vùng ven biển lúc nào cũng yên bình, đánh giá thấp rủi ro lớn nhất của ĐBSCL.

**9.6. ↳ Không xóa thì nó kéo lệch hết đường hồi quy sao?**  
🗣️ Dạ tụi em xử lý bằng **2 cách song song**: một là giữ nguyên và gắn cờ `domain_outlier_flag`, báo cáo cả **2 chế độ (`Dual-Regime`)**: đủ **`127` dòng** (có mất trắng) **và `125` dòng** (tạm tách `2` điểm mất trắng để xem bình thường mô hình chạy sao); hai là dùng hàm mất mát **`Huber Loss`** để mô hình không bị `2` điểm đó kéo lệch.

**9.7. ↳ Trong bảng có `16` cột khí tượng, sao đưa vô mô hình em bỏ hết giữ có `5` biến? Phí vậy?**  
🗣️ Dạ **không bỏ là mô hình bị rối nặng** (*đa cộng tuyến*), tại mấy biến đó **nói lặp lại thông tin y chang nhau**. Có tới `12` cặp tương quan $|r| \ge 0{,}79$ — ví dụ `nhiệt độ cao nhất` với `số ngày nóng > 35°C` giống nhau tới **`r = 0,962`**. Đưa cả hai vô thì máy không biết chia công trạng cho biến nào, hệ số nhảy loạn xạ.

**9.8. ↳ Em hay nhắc `VIF` — nói dễ hiểu `VIF` là gì, và giảm từ mấy xuống mấy?**  
🗣️ Dạ `VIF` cứ hiểu là **thước đo độ "nói lặp lại"** của một biến so với mấy biến còn lại. `VIF = 1` là độc lập sạch sẽ; **trên `10` là trùng lặp nặng**. Tập thô ban đầu của tụi em có **VIF lớn nhất tới `53,47`** *(thậm chí nhét `11` biến vào OLS nó vọt lên `353,84`)*. Khi rút còn `5` biến thì VIF tụt xuống **`3,55` (thô)** và chỉ còn **`2,72` (sau khử `Tỉnh × Vụ`)**.

**9.9. ↳ Em chọn `5` biến nào, dựa vào đâu?**  
🗣️ Dạ chọn theo **5 cơ chế vật lý khác nhau**, không giẫm chân nhau: `vpd_mean_kpa` (khô nóng, đã gộp nhiệt & ẩm), `precip_total_mm` (mưa trong vụ), `ws2m_mean_ms` (gió), `pre_season_rain_90d_mm` (mưa trữ `90` ngày trước vụ), và `oni_pre_season` (ENSO). Tụi em cũng có chạy đối chiếu với chọn biến tự động (`Forward, Backward, Stepwise AIC` — Slide Phụ lục `B1`) và phạt `Ridge/Lasso`.  
*(Code: [run_eda_and_modeling.py dòng 48–63](../scripts/run_eda_and_modeling.py#L48-L63).)*

**9.10. ↳ Cột `Tỉnh` với `Mùa vụ` là chữ, sao không đánh số `An Giang = 1, Bến Tre = 2, Cà Mau = 3` (`LabelEncoder`) cho nhanh?**  
🗣️ Dạ đánh vậy là **máy tính hiểu bậy** ngay: nó tưởng `Cà Mau (3)` lớn gấp `3` lần `An Giang (1)`, hay trung bình của `An Giang` với `Cà Mau` là `Bến Tre`.

**9.11. ↳ Thế không đánh số thì em đưa vô mô hình bằng cách nào?**  
🗣️ Dạ với họ hồi quy chính, em dùng **`Fixed-Effects Centering`** — nói dễ hiểu là **trừ đi mức trung vị mọi năm của chính cặp `(Tỉnh × Vụ)` đó**. Lúc này máy không cần so An Giang cao hơn Bến Tre nữa, mà học câu hỏi: *"Năm nay thời tiết lệch hơn bình thường của tỉnh này, vụ này bao nhiêu → năng suất lên hay xuống bấy nhiêu?"*. Còn với `Random Forest` chạy trực tiếp (`Shallow_RF_Direct`) thì dùng **One-Hot Encoding** (mỗi tỉnh/vụ một cột `0/1`).  
*(Code: [run_eda_and_modeling.py dòng 280–336](../scripts/run_eda_and_modeling.py#L280-L336).)*

**9.12. ↳ Chuẩn hóa `Z-score` để làm gì? Làm sao không bị lộ dữ liệu tương lai?**  
🗣️ Dạ vì lượng mưa tính bằng **hàng trăm `mm`** còn `VPD` chỉ cỡ **`0,8 kPa`** — chênh nhau cả mấy trăm lần. Nếu không chia cho độ lệch chuẩn (`std`) đưa về cùng thang đo thì các mô hình có phạt `Ridge/Lasso/Huber` sẽ phạt bất công. Để **không leakage**, trung vị và `std` **chỉ tính trên tập `Train` quá khứ**, xong mới lấy đúng con số đó áp sang `Val` và `Test`.

---

## VẤN ĐỀ 10 — Thiết lập thực nghiệm & chống rò rỉ dữ liệu *(Slide 6)*

**10.1. Thầy: Em chia `Train / Val / Test` sao? Sao không dùng `train_test_split` trộn ngẫu nhiên `80/20`?**  
🗣️ Dạ **cấm trộn ngẫu nhiên (`no shuffle`)** vì đây là dữ liệu theo năm (`2015 → 2024`). Nếu bốc ngẫu nhiên là lấy năm `2024` đi dạy máy đoán năm `2016` — dùng tương lai đoán quá khứ, sai thực tế. Em chia thẳng từ quá khứ tới tương lai:
- **`Train`:** `2015–2020` (`54` dòng Tuyến B / `75` dòng Tuyến A ĐX).
- **`Val` / `Expanding-Window CV`:** `2019–2022` (chốt siêu tham số & chọn mô hình thắng).
- **`Test khóa kín`:** `2023–2024` (`18` dòng Tuyến B / `26` dòng Tuyến A ĐX — chỉ mở đúng 1 lần cuối cùng).

**10.2. ↳ `Expanding-Window CV` là cái gì, giải thích nôm na thôi?**  
🗣️ Dạ giống y như **đi thi theo từng năm thật** vậy thầy:
- Vòng 1: học `2015–2018` → đoán thử `2019`.
- Vòng 2: học `2015–2019` → đoán thử `2020`.
- Vòng 3: học `2015–2020` → đoán thử `2021`.
- Vòng 4: học `2015–2021` → đoán thử `2022`.  
Tập học cứ **phình dần ra** theo thời gian, luôn dùng quá khứ đoán năm kế tiếp, rồi gom lỗi cả 4 năm tính trung bình.  
*(Code: [run_eda_and_modeling.py dòng 439–460](../scripts/run_eda_and_modeling.py#L439-L460).)*

**10.3. ↳ Gom lại em có mấy "chốt chặn" chống rò rỉ dữ liệu (`Data Leakage`)?**  
🗣️ Dạ **4 chốt**: (1) Cấm `area_ha` và `production_t`; (2) Chia `Past → Future`, không shuffle; (3) Chuẩn hóa/trừ trung vị chỉ `fit` trên `Train` của từng fold; (4) Không nhìn trộm `Test` để chỉnh tham số hay chọn mô hình thắng (cố định `RANDOM_SEED = 42`).

**10.4. ↳ `Baseline` là gì? Sao Tuyến B em dựng tới `3` cái Baseline lận?**  
🗣️ Dạ `Baseline` là **mốc đoán "ngây thơ" nhất** để làm vạch xuất phát — mô hình của mình mà không thắng nổi nó thì coi như vô dụng. Em dựng `3` bậc tăng dần độ khó:
1. **`Mean Predictor`** (`0,645 CV / 0,695 Test`): đoán đúng `1` con số trung bình cho mọi tỉnh, mọi vụ.
2. **`Group Mean`** (`0,294 / 0,326`): đoán bằng trung bình riêng của từng cặp `Tỉnh × Vụ`.
3. **`Baseline_Median`** (`0,262 / 0,300`): đoán bằng **trung vị** riêng của từng cặp `Tỉnh × Vụ` *(mốc khó nhất vì đỡ bị ngoại lệ kéo)*.  
Ngoài ra có thêm mô hình đối chứng **`Structural_FE_Plus_Trend`** (`0,1988 CV / 0,1335 Test`): chỉ dùng `Tỉnh × Vụ + xu hướng năm`, **không có khí tượng**.

**10.5. ↳ Em chấm điểm bằng mấy thước đo? Nói ý nghĩa dễ hiểu từng cái?**  
🗣️ Dạ đủ **`5` độ đo** Hồi quy *(kèm thời gian chạy `ms` và độ dễ giải thích)*:
- **`MAE` (`tấn/ha`):** trung bình đoán lệch bao nhiêu tấn/ha (lệch `0,14` nghĩa là sai quanh `1,4 tạ/ha`).
- **`MSE` & `RMSE`:** bình phương sai số lên trước khi tính trung bình → **phạt rất nặng** mấy ca đoán hụt sâu.
- **`MAPE` (`%`):** sai lệch bao nhiêu phần trăm (Tuyến B khoảng `2,17%`).
- **$R^2$:** mô hình giải thích được mấy phần biến thiên của năng suất (`0,954` là `95,4%`; âm `-0,145` ở `Mean Predictor` là đoán còn tệ hơn lấy trung bình tập Test).

**10.6. ↳ Sao em chọn `MAE` làm thước đo chính chứ không phải `RMSE` hay $R^2$?**  
🗣️ Dạ vì `2` lý do: thứ nhất là **rất dễ hiểu với người làm nông nghiệp**; thứ hai là `RMSE` bình phương lên nên chỉ cần `1–2` năm hạn mặn Bến Tre lệch `5 tấn` là nó **át hết `125` dòng còn lại**, còn `MAE` ít bị méo quá mức bởi ngoại lệ.

---

## VẤN ĐỀ 11 — Kiểm định OLS & So sánh các mô hình *(Slide 7–9)*

**11.1. Thầy: Sao không nhảy vô chạy `Random Forest` luôn mà còn phải kiểm định `4` giả định của `OLS` (`GĐ1–GĐ4`)?**  
🗣️ Dạ để có **bằng chứng toán học giải thích vì sao hồi quy tuyến tính cơ bản (`OLS`) không đủ**, rồi mới hợp lý khi nâng cấp lên `Huber` và `Ridge/Lasso` ạ ([Hình 07](../results/figures/07_ols_assumptions_diagnostics_gd1_gd4.png)).

**11.2. ↳ Kiểm xong thấy `OLS` dính lỗi gì?**  
🗣️ Dạ dính **2 lỗi lớn**:
- Trên `13` tỉnh Đông Xuân (`n = 127`), `2` năm mất trắng Bến Tre làm phần dư lệch hẳn → vi phạm **GĐ2 (phân phối chuẩn)**, kiểm định **Shapiro-Wilk $p < 10^{-10}$**. Thử tách `2` dòng đó ra thì chỉ số **AIC giảm ngay `107,8` điểm** (`273,3 → 165,5`).
- Trên cụm `HT–TĐ` (`n = 130`), kiểm định **White ($p = 0{,}033$)** báo vi phạm **GĐ4 (phương sai phần dư không đều)** → phải dùng sai số chuẩn vững **`HC3`** thay vì cổ điển.

**11.3. ↳ Vậy em chạy tất cả bao nhiêu mô hình?**  
🗣️ Dạ đủ hết khung yêu cầu môn học (`Baseline`, `OLS`, `Ridge/Lasso`, `Random Forest`, `Gradient Boosting`) và làm thêm `Huber`, `Decision Tree`, `SVR`, `MLP` — tổng **`21` cấu hình ở Tuyến B** và **`15` cấu hình ở Tuyến A**.

**11.4. ↳ Trên *Tuyến B (`90` dòng)*, mô hình nào thắng và thắng bao nhiêu?**  
🗣️ Dạ xét đúng trên **Expanding-CV** ([Hình 03A–B](../results/figures/03_model_comparison_tier1_and_tier2.png)), **`Huber_Anomaly_Ortho5_Trend` đứng nhất với `CV MAE = 0,1771`** — giảm **`72,5%`** so với `Mean Predictor` (`0,6450`), giảm **`32,5%`** so với `Baseline_Median` (`0,2624`, khoảng tin cậy Bootstrap `95%` nằm hoàn toàn dưới `0`).  
Ra **Test khóa kín `2023–2024`**, `Ridge+Trend` đạt **`0,1369`** (`MAPE 2,17%`, $R^2 = 0{,}954$), `Lasso+Trend` **`0,1374`**, `Huber+Trend` **`0,1447`** (`MAPE 2,25%`, $R^2 = 0{,}949$) — giảm trên **`54%`** so với `Baseline_Median` (`0,3002`).

**11.5. ↳ Còn trên *Tuyến A (`13` tỉnh)* thì sao?**  
🗣️ Dạ càng thấy rõ sức mạnh của `Huber` ([Hình 03C](../results/figures/03_model_comparison_tier1_and_tier2.png)):
- **Đông Xuân đủ `127` dòng:** **`OLS` thuần bị hạn mặn đánh sập (`CV = 0,7180`)**, thua ngược Baseline (`0,5070`) tới `+41%`. Còn **`Huber` đứng #1 (`0,4482`)**.
- **Đông Xuân `125` dòng (tạm bỏ 2 năm mất trắng Bến Tre):** **`Huber+Trend` vẫn #1 (`0,3519`**, Baseline `0,4158`, OLS `0,5053`).
- **Cụm `HT–TĐ` (`130` dòng):** **`Ridge` #1 CV (`0,1883`**, Baseline `0,2450`), sát nút là `Huber+Trend` (`0,1904`).

**11.6. ↳ Khoan, thầy soi cột *Test* của Tuyến A kìa! Sao `Baseline_Median_Prov` lại thấp hơn `Huber`/`Ridge`?**  
🗣️ Dạ đúng rồi thầy, em không giấu chỗ này: trên Test `2023–2024`, `Baseline_Median_Prov` đạt `0,3019` (`127`) / `0,2915` (`125`) / `0,2919` (`HT–TĐ`), thấp hơn `Huber` (`0,4086` / `0,3262`) và `Ridge` (`0,3585`). Nguyên nhân là khi gom chung `13` tỉnh khác hẳn vùng sinh thái vô `1` bộ hệ số khí tượng, mà `2023–2024` lại không gặp cú sốc mất trắng mặn như `2016/2020`, thì dự báo bằng chính trung vị tỉnh tỏ ra an toàn hơn. Điểm này ăn khớp với thí nghiệm chuyển giao `10` tỉnh ở `12.6`.

**11.7. ↳ Sao mấy mô hình nghe "xịn" như `Random Forest`, `GBR`, `SVR-RBF`, `MLP` lại thua `Huber` với `Ridge`?**  
🗣️ Dạ vì **3 lý do thực tế**:
1. **Ít dòng quá (`n = 72` dòng dev Tuyến B):** Mô hình phức tạp rất dễ **học vẹt nhiễu** (*overfitting*). Bằng chứng rõ nhất là **`SVR-RBF`**: điểm `Train` đẹp lung linh (`0,078`), nhưng ra `Test` vọt lên **`0,3372`**, tệ hơn cả đoán trung vị!
2. **Họ Cây không ngoại suy vượt trần được:** Năng suất lúa tăng dần qua các năm (`year_z`). `Decision Tree`, `Random Forest` (`0,218`), `GBR` (`0,219`) chia dữ liệu thành các bậc thang nên tới năm `2023–2024` cao hơn quá khứ thì chúng **không phóng thẳng lên tiếp** tốt bằng đường thẳng.
3. **Nhanh & dễ hiểu hơn:** `Huber/Ridge` chạy nhanh gấp **`3` lần** `Random Forest` (`169–191 ms` vs `569 ms`) và đọc rõ hệ số từng yếu tố thời tiết, còn `MLP` là hộp đen.

**11.8. ↳ Nói nôm na `Huber` khác gì `OLS` mà chịu ngoại lệ giỏi vậy?**  
🗣️ Dạ `OLS` **bình phương sai số** — đoán lệch `5 tấn/ha` nó phạt thành **`25`**, nên chỉ `2` năm Bến Tre mất trắng là nó sợ quá, **bẻ ngoặt cả đường hồi quy** chạy theo. Còn `Huber` khôn hơn: lỗi nhỏ thì bình phương cho mượt giống `OLS`, nhưng hễ gặp điểm lệch quá ngưỡng (thiên tai) thì nó chỉ phạt **tuyến tính** (lệch `5` chỉ tính mức `5`), nên không bị `2` năm mất trắng "giật dây".

**11.9. ↳ Bắt bẻ lớn nè! Trên *Test Tuyến B*, `MLP_Tanh` (`0,1237`) thấp hơn `Huber+Trend` (`0,1447`). Sao em không chọn `MLP_Tanh` làm mô hình tốt nhất?**  
🗣️ Dạ nếu thấy `Test` thấp rồi quay xe chọn `MLP_Tanh` là phạm lỗi **nhìn trộm đề thi (`data snooping`)** ạ! Tập `Test` chỉ có **`18` dòng (`2` năm)** nên dễ hên xui. Quy tắc chuẩn là phải chốt mô hình trên **Expanding-CV `4` năm (`2019–2022`)** — mà trên CV thì **`Huber+Trend` (`0,1771`)** thắng rõ `MLP_Tanh` (`0,2061`).

**11.10. ↳ Thôi bỏ `MLP_Tanh`. Nhưng `Structural_FE_Plus_Trend` *không dùng một biến khí tượng nào* vẫn thắng trên Test Tuyến B (`0,1335` < `0,1369`) — vậy khí tượng có ích gì đâu?**  
🗣️ Dạ em trả lời thẳng thắn là:
- Trên **`Test` `2023–2024`**, `3` tỉnh thượng nguồn không dính cú sốc thời tiết lớn nào, nên **xu hướng tăng theo năm** (giống mới, kỹ thuật canh tác) gánh hầu hết biến động.
- Còn nhìn rộng ra **`4` năm Expanding-CV (`2019–2022`)**, thêm khí tượng vào **giảm được `~10,9%` sai số** (`0,1988 → 0,1771`).
- Nên tụi em **không phóng đại** khí tượng là yếu tố quyết định số 1; vai trò đúng của nó là **giải thích phần trồi sụt từng năm quanh đường xu hướng công nghệ**.

**11.11. ↳ Có phải do em chọn sai lịch thời vụ nên khí tượng mới thua `0,1335` trên Test không?**  
🗣️ Dạ **không phải** ạ — trong thí nghiệm `14` kịch bản lịch ở [Vấn đề 4](#vấn-đề-4--lịch-thời-vụ--ngày-bắt-đầu-kết-thúc-chuỗi-gắt-nhất), dù dịch từ `-30` đến `+30` ngày, **không có kịch bản nào** kéo Test MAE của mô hình khí tượng xuống dưới `0,1335` được. Đó là đặc điểm tự nhiên của `2` năm `2023–2024`.

**11.12. ↳ Đọc các hệ số của `Huber` (`regularization_ols_ridge_lasso_huber_coefs.csv`) xem biến nào kéo tăng, biến nào kéo giảm?**  
🗣️ Dạ ở bản `Huber_Robust_a10`: tăng mạnh nhất là **xu hướng năm `year_z` (`+0,125`)**; kéo giảm là **ENSO `oni_pre_season` (`-0,065`)** và **gió `ws2m` (`-0,050`)**; kéo tăng nhẹ là **mưa trong vụ (`+0,017`)** và **mưa `90` ngày tiền vụ (`+0,010`)**; riêng **`vpd_mean_kpa` là `+0,089`**.

**11.13. ↳ Ơ kìa! Hồi nãy em bảo tương quan `VPD` là âm (`-0,16`), sao chui vô `Huber` nó lại thành dương (`+0,089`)?**  
🗣️ Dạ tại `-0,16` là nhìn **riêng lẻ `1` mình `VPD`**, còn `+0,089` là **khi đã giữ cố định mưa và ENSO** trong cùng phương trình (trong ngày ít mưa, trời nắng ráo/VPD nhỉnh hơn có khi đi kèm nhiều ánh sáng giúp lúa quang hợp — vì mình thiếu biến giờ nắng nên `VPD` gánh ké một phần). Và khi chạy **`Lasso`** (tự lọc biến), `Lasso` cũng đã **ép `VPD` về đúng `0`**, chỉ giữ lại `year_z (+0,133)` và `ws2m (-0,019)` thôi ạ.

---

## VẤN ĐỀ 12 — Phân tích lỗi, độ nhạy & hướng phát triển *(Slide 10–11)*

**12.1. Thầy: Mô hình đoán *sai nặng nhất* ở đâu? `LOYO` là em làm kiểu gì?**  
🗣️ Dạ **`LOYO` (*Leave-One-Year-Out*)** nghĩa là muốn kiểm năm nào thì **tạm che năm đó đi**, cho `Huber` học `9` năm còn lại rồi đoán thử năm bị che. Chạy hết `10` năm Đông Xuân trên `13` tỉnh ([Hình 05](../results/figures/05_residual_attribution_salinity_13provinces.png)), **cả `5/5` cú đoán hụt nặng nhất đều rơi vào `3` tỉnh ven biển năm hạn mặn**: `Bến Tre 2020 (-5,05)`, `Bến Tre 2016 (-4,71)`, `Cà Mau 2017 (-3,12)`, `Trà Vinh 2020 (-2,98)`, `Trà Vinh 2016 (-2,12 tấn/ha)`.  
*(Code: [run_eda_and_modeling.py dòng 902–921](../scripts/run_eda_and_modeling.py#L902-L921).)*

**12.2. ↳ Chắc gì do xâm nhập mặn, lỡ năm đó ở Bến Tre trời ít mưa hơn thì sao?**  
🗣️ Dạ tụi em chứng minh bằng **"Nghịch lý mưa Bến Tre (`2015 vs 2020`)"**: so đúng cùng tỉnh **Bến Tre**, năm `2020` có `ONI` (`+0,72`) và `VPD` (`0,801`) **gần y chang `2015`** (`+0,70`; `0,813`). Thậm chí **mưa `90` ngày tiền vụ năm `2020` còn nhiều hơn `2015` tới `+44%`** (`717,4` vs `497,9 mm`)! Vậy mà `2015` thu **`5,09 tấn/ha`**, còn `2020` mất trắng **`0,04 tấn/ha`**. Rõ ràng không phải thiếu mưa tại tỉnh, mà là **biến bị thiếu ngoài khí tượng (`OVB`): nước mặn tràn vô do thiếu dòng chảy từ thượng nguồn sông Mê Kông**.

**12.3. ↳ Thế sao sang đợt El Niño `2024`, ven biển lại không mất trắng như El Niño `2016`?**  
🗣️ Dạ trong dữ liệu, **`12/12` tỉnh có số liệu `2016` đều tăng năng suất ĐX `2024`** *(Cà Mau trống `2016` nên so `12` tỉnh)* — mạnh nhất là `Bến Tre (+5,04)`, `Trà Vinh (+2,66)`, `Kiên Giang (+1,60)`, `Bạc Liêu (+0,99 tấn/ha)`.

**12.4. ↳ Có chắc `100%` là nhờ nông dân xuống giống sớm né mặn không?**  
🗣️ Dạ **không dám khẳng định `100%`**, tụi em chỉ nêu đó là **giả thuyết bối cảnh** phù hợp với báo cáo Bộ NN&PTNT (đẩy sớm lịch gieo + vận hành cống ngăn mặn như Cái Lớn – Cái Bé, Ba Lai). Ngoài ra trong chính số liệu thì `ONI 2024` (`+1,90`) cũng nhẹ hơn `2016` (`+2,45`), và mưa tiền vụ Bến Tre `2024` cao hơn (`892,1` vs `522,9 mm`). Vì không có ngày gieo thực tế với độ mặn `g/l` nên tụi em không kết luận nhân quả.

**12.5. ↳ Siêu tham số $\alpha$ của `Ridge`/`Huber` có phải em mò "ăn may" đúng `1` số đẹp không?**  
🗣️ Dạ không ạ ([Hình 08](../results/figures/08_hyperparameter_alpha_sensitivity.png)). Đường CV MAE của **`Huber` phẳng lì** trên cả dải rộng $\alpha$ từ `0,1` tới `100` (`0,178–0,183`), `Ridge` cũng rất mượt trong `[2; 25]`. Chỉ có `Lasso` là hỏng khi $\alpha > 0{,}1$ vì nó ép hết hệ số về `0`.

**12.6. ↳ Đem mô hình học từ `3` tỉnh thượng nguồn đi đoán cho mấy tỉnh khác có xài được không?**  
🗣️ Dạ tụi em thử `2` bài ([Hình 06](../results/figures/06_spatial_generalization_ood_check.png) & Slide Phụ lục `B2`):
- **Ngoại kiểm `OOD 7 dòng`** (`Tiền Giang` TĐ 21–24, `Vĩnh Long` HT/TĐ 23, `Cà Mau` HT 24 — dùng độ lệch so với trung vị mùa): **giảm `23,6%` sai số** (`0,1884 → 0,1440`), riêng `Cà Mau` đoán lố lên `+0,31 tấn/ha` đúng chất ven biển.
- **Chuyển giao sang `10` tỉnh ĐX `2023–2024`:** lấy nguyên độ dốc khí tượng của `3` tỉnh thượng nguồn áp cho `10` tỉnh còn lại thì **sai `0,4596`**, tệ hơn đoán bằng trung vị của chính từng tỉnh (`0,2845`). Kết luận rất rõ: **không mang máy móc `1` bộ hệ số thượng nguồn đi áp cho vùng ven biển được**.  
*(Code: [run_eda_and_modeling.py dòng 788–839, 923–943](../scripts/run_eda_and_modeling.py#L788-L839).)*

**12.7. ↳ Nếu được làm tiếp, em nâng cấp cái gì trước tiên?**  
🗣️ Dạ theo đúng `4` nút thắt của bài: (1) Thêm **độ mặn thực đo (`g/l`)** ở các trạm cửa sông và **lưu lượng Mê Kông** tại Tân Châu – Châu Đốc; (2) Thêm **bức xạ mặt trời / giờ nắng** và **ngày gieo–gặt thực tế** (hoặc trích từ ảnh vệ tinh `NDVI/EVI`); (3) Xuống **cấp huyện** để tăng số dòng lên hàng trăm–nghìn, lúc đó mới test lại mấy mô hình phi tuyến; (4) Chuyển sang **dự báo sớm giữa vụ** (dùng `30–60` ngày thời tiết đầu vụ).

---

## VẤN ĐỀ 13 — Thuyết trình 15 phút & Demo Dashboard 2 phút nói gì? *(Slide 1–12)*

**13.1. Hỏi: `15` phút chia giữa Giàu với An sao cho vừa khít?**  
- **Giàu (`3123410088`) — Slide `1 → 6` (`6 phút 15 giây`).**
- **An (`3123410004`) — Slide `7 → 12` (`8 phút 45 giây`, gồm `2 phút` Demo Dashboard).**

**13.2. ↳ Slide 1–2 (`0:00 – 1:45`) Giàu nói gì?**  
- **Slide 1 (`45s`):** 🗣️ *"Em chào Thầy và các bạn. Em là Ngọc Giàu, cùng bạn Ngọc An trình bày đồ án phân tích mối liên hệ giữa khí tượng và năng suất lúa ở `13` tỉnh ĐBSCL theo `3` mùa vụ (`2015–2024`). Nhóm tập trung sâu vào `1` bài toán là **Hồi quy** theo thời gian và đóng gói Dashboard offline tái lập `100%`."*
- **Slide 2 (`1p`):** 🗣️ Nói `3` vụ thời tiết ngược nhau (ĐX khô/mặn · HT nóng `> 35°C` · TĐ mưa lũ/gió mạnh) → gộp chung dính **Nghịch lý Simpson**, mẫu nhỏ dùng mô hình nặng dễ học vẹt. Đọc nhanh `4` câu hỏi nghiên cứu (nút thắt từng vụ · mô hình nào tốt nhất · sai nặng nhất ở đâu · kết quả có vững không) và nhấn mạnh là **nghiên cứu hồi cứu**, không khẳng định nhân quả tuyệt đối.

**13.3. ↳ Slide 3 (`1:45 – 2:45`, `1p`) Giàu nói gì về Dữ liệu & Data Card?**  
🗣️ *"Nhóm ghép `5` nguồn: NSO `13` tỉnh (đã nâng cấp `2019` chính thức theo NGTK `2021`), NGTK cấp tỉnh tách `3` vụ (khớp NSO dưới `0,2%`), khí tượng ngày NASA POWER (`21` ô đất liền), ranh giới GADM v4.1 tính **trung bình trọng số diện tích**, và ENSO (NOAA ONI), cắt vụ bằng khung tham chiếu `3` tiểu vùng từ `17` bản ghi/`9` nguồn. Chia `2` tuyến song hành: **Tuyến A** `13` tỉnh (`127` ĐX — trống thật `3` năm Cà Mau `2015, 2016, 2018`, không bịa — và `130` cụm HT–TĐ); **Tuyến B** `90` dòng tách `3` vụ tại An Giang, Kiên Giang, Cần Thơ (chiếm **`40,5%`** sản lượng cả vùng), thêm `7` dòng OOD và `540` dòng độ nhạy. Đạt `0%` ô trống, có mã `SHA-256` và **`0 PII`**."*

**13.4. ↳ Slide 4–5 (`2:45 – 5:15`, `2p30s`) Giàu nói gì về EDA, `3σ`, Simpson & VIF?**  
- **Slide 4 (`1p15s`, Hình 01):** 🗣️ Chỉ bên trái: ĐX cao nhất (trung vị **`7,33`**) > HT (`5,69`) > TĐ (`5,51`), nhưng **Thu Đông tăng nhanh nhất (`+0,078 t/ha/năm`)**. Chỉ bên phải: kiểm định `3σ` bắt **`0`** ngoại lệ ở Tuyến B, **`4`** cú sốc ven biển ở Tuyến A (`Bến Tre ĐX 2016: 0,05`, `2020: 0,04`, `Cà Mau 2017: 3,00`, `BT HT–TĐ 2020: 3,47`) → **không xóa thiên tai thật**, đánh giá **Dual-Regime (`127` vs `125`)** + **Huber Loss**.
- **Slide 5 (`1p15s`, Hình 02):** 🗣️ Kể **Nghịch lý Simpson**: gộp `3` vụ thấy mưa âm (`-0,74`), ngày khô dương (`+0,88`), nóng dương (`+0,48`); khử `Tỉnh × Vụ` là **`8/8` biến đảo dấu** (mưa **`+0,37, p = 0,0003`**, mưa lớn `+0,38`). Đọc điểm yếu từng vụ: ĐX cần mưa tiền vụ (`+0,41`); HT sợ khô nóng (`ngày khô -0,51`, `VPD -0,42`); TĐ sợ **gió 2m (`-0,61`)**. Chốt đa cộng tuyến: **VIF `53,47` → `2,72`** nhờ `VPD`, `5` biến trực giao và `Ridge/Lasso`.

**13.5. ↳ Slide 6 (`5:15 – 6:15`, `1p`) Giàu chốt tiền xử lý và chuyển mic cho An sao?**  
🗣️ Nêu `4` chốt chống leakage (cấm `area`/`production` · chia `Past → Future` không shuffle: `Train 15–20`, `Expanding-CV 19–22`, khóa `Test 23–24` · chuẩn hóa chỉ `fit` trên Train · `seed = 42`), kể thang mô hình (`Baseline → OLS → Ridge/Lasso/Huber → DT/RF/GBR/SVR/MLP`) chấm bằng `5` độ đo (`MAE, MSE, RMSE, MAPE, R²`), tốc độ & độ dễ hiểu → *"Em mời bạn Ngọc An trình bày tiếp phần kiểm định, mô hình và demo ạ."*

**13.6. ↳ Slide 7–8 (`6:15 – 8:45`, `2p30s`) An nói gì về OLS & Tuyến B?**  
- **Slide 7 (`1p`, Hình 07):** 🗣️ *"Kiểm `4` giả định OLS thấy `2` vi phạm buộc phải nâng cấp: Tuyến A ĐX hỏng **chuẩn phần dư (Shapiro-Wilk $p < 10^{-10}$)** do `2` năm Bến Tre (tách ra **AIC giảm `107,8` điểm**) → chuyển sang **Huber Loss**; cụm HT–TĐ hỏng **phương sai đều (White $p = 0,033$)** → báo cáo **`HC3`**."*
- **Slide 8 (`1p30s`, Hình 03A–B):** 🗣️ Đọc `Baseline`: `Mean` (`0,645 CV / 0,695 Test`), `Median` (`0,262 / 0,300`). Chọn đúng kỷ luật trên CV: **`Huber+Trend` #1 (`0,1771`**, giảm `72,5%` vs Mean, `32,5%` vs Median). Trên Test: **`Ridge/Lasso+Trend` đạt `0,1369–0,1374` (`MAPE 2,17%`, $R^2 = 0{,}954$)**. Giải thích ngắn: họ Cây không ngoại suy xu hướng tăng & chậm gấp `3×` (`569` vs `169 ms`); **`SVR-RBF` học vẹt nặng (`0,078 → 0,3372`)**; `MLP` hộp đen và kém hơn CV.

**13.7. ↳ Slide 9–10 (`8:45 – 11:30`, `2p45s`) An nói gì về Tuyến A & LOYO?**  
- **Slide 9 (`1p15s`, Hình 03C):** 🗣️ Trên `13` tỉnh ĐX `127` dòng, **`OLS` sập lên `0,7180` CV** (thua Baseline `0,5070` tới `+41%`), còn **`Huber` #1 CV cả `2` chế độ** (`0,4482` đủ `127`; `0,3519` trên `125`). Cụm HT–TĐ: **`Ridge` (`0,1883`)**, `Huber+Trend` (`0,1904`). Đọc hệ số `Huber`: `year_z (+0,125)` tăng mạnh nhất; `ONI (-0,065)` và `gió 2m (-0,050)` kéo giảm; `mưa (+0,017)` dương.
- **Slide 10 (`1p30s`, Hình 05):** 🗣️ `5/5` lỗi LOYO lớn nhất nằm ở `3` tỉnh ven biển (`BT 2020: -5,05`, `BT 2016: -4,71`, `CM 2017: -3,12`, `TV: -2,98 / -2,12`). Kể **Nghịch lý mưa Bến Tre `2015 vs 2020`** (`+44%` mưa tiền vụ vẫn sập `5,09 → 0,04` → **OVB mặn thượng nguồn**). Chốt El Niño `2024 vs 2016`: **`12/12` tỉnh tăng năng suất ĐX** (`BT +5,04`, `TV +2,66`) — nói rõ *"phù hợp giả thuyết bối cảnh về đẩy sớm lịch gieo và cống ngăn mặn, chưa kiểm chứng trực tiếp bằng ngày gieo thực tế"*.

**13.8. ↳ Slide 11 (`11:30 – 12:30`, `1p`) An nói gì về `3` thí nghiệm độ nhạy?**  
🗣️ (1) **Tham số $\alpha$ (Hình 08):** `Huber` (`0,178–0,183`) và `Ridge` phẳng trên dải rộng → không ăn may. (2) **Lịch `±10/±15` ngày & không gian (Hình 04):** nhắc khung `107–124` ngày là giả định từ `17` bản ghi/`9` nguồn; `Ridge+Trend` giữ `Test MAE 0,137–0,168 < Baseline (0,300)` ở cả `5` mức; `Zonal` tốt hơn `1 điểm` (`CV 0,188` vs `0,194`). (3) **OOD `7` dòng (Hình 06):** giảm **`23,6%`** sai số (`0,188 → 0,144`).

**13.9. ↳ Slide 12 (`12:30 – 15:00`) Demo Dashboard `2` phút bấm đúng mấy nút nào, chốt `30` giây sao?**  
Chuyển sang tab [dashboard/index.html](../dashboard/index.html):
- **Tab 1 (`30s`):** Chọn **`Bến Tre`** chỉ `2` cú sập `2016, 2020` → bấm nút *Tương quan thô ↔ Tương quan thực* cho thầy thấy `8/8` biến đảo dấu.
- **Tab 2 (`30s`):** Lướt nhanh bảng `21` mô hình Tuyến B, OLS `GĐ1–GĐ4` và đồ thị $\alpha$.
- **Tab 3 (`60s`):** Chọn **`An Giang · Thu Đông`** → bấm **Gió bão mạnh** (năng suất tụt, hiện thanh đóng góp từng biến $\beta \cdot z$) → đổi sang **`Bến Tre · Đông Xuân`** → kéo **El Niño mạnh** để bật **cảnh báo OVB xâm nhập mặn**.
- **Chốt `30s` trên Slide 12:** 🗣️ *"Tóm lại tụi em đã giải quyết trọn `4` câu hỏi: làm rõ Nghịch lý Simpson, chứng minh `Huber` & `Ridge/Lasso+Trend` hợp nhất cho dữ liệu bảng mẫu nhỏ, định lượng OVB mặn ven biển và đóng gói Dashboard offline. Hướng tới sẽ bổ sung độ mặn `g/l`, lưu lượng Tân Châu–Châu Đốc, giờ nắng, cấp huyện + NDVI và dự báo giữa vụ. Em cảm ơn Thầy ạ!"*

**13.10. ↳ Khi nào thì bật `3` Slide Phụ lục và Hình 09?**  
- Bị hỏi chọn biến tự động → **Phụ lục `B1`**.
- Bị hỏi ngoại kiểm OOD `7` dòng / chuyển giao `10` tỉnh / tài liệu tham khảo → **Phụ lục `B2`**.
- Bị hỏi dùng AI & chia việc → **Phụ lục `B3`**.
- Bị hỏi xoáy lịch lệch `±30` ngày / lệch ngẫu nhiên / tháng cố định → mở ảnh **[Hình 09](../results/figures/09_calendar_robustness_extended.png)**.

---

## VẤN ĐỀ 14 — Dùng AI, chia việc, chạy lại code & ôn tập 7 ngày

**14.1. Thầy: Nhóm có dùng Chatbot AI không? Dùng vô việc gì?**  
🗣️ Dạ có, tụi em khai báo đầy đủ trong [AI_USE_AND_CONTRIBUTION_LOG.md](../docs/AI_USE_AND_CONTRIBUTION_LOG.md). AI chỉ phụ giải thích khái niệm thống kê, gợi ý sườn code Python/JS/HTML, sửa bug và chỉnh đẹp biểu đồ.

**14.2. ↳ Làm sao thầy biết tụi em không copy–paste mù quáng?**  
🗣️ Dạ toàn bộ dữ liệu gốc tụi em tự tải, lưu mã `SHA-256`, mở PDF kiểm tay từng dòng lạ (như `3` năm Cà Mau trống và `2` năm Bến Tre mất trắng), tự đối soát lại với file CSV đầu ra, và **tự thiết kế các thí nghiệm riêng** cho ĐBSCL (độ nhạy lịch tới `±30` ngày + `Zonal vs 1 điểm`, `Dual-Regime 127 vs 125` + nghịch lý mưa Bến Tre `2015 vs 2020`, `OOD 7 dòng` & chuyển giao `10` tỉnh).

**14.3. ↳ Hai bạn chia việc nhau sao?**  
🗣️ Dạ **`50 / 50`** và cùng kiểm chéo hết: **Giàu** lo dữ liệu lúa, `DATA_CARD`, EDA/Simpson, kiểm định OLS `GĐ1–GĐ4`, biên tập báo cáo & Slide `1–6`; **An** lo khí tượng NASA/GADM/ONI, thiết lập `Past → Future`, so sánh mô hình, LOYO & độ nhạy, Dashboard, Notebook & Slide `7–12` + Demo.

**14.4. ↳ Giờ chép sang máy thầy *không có mạng*, chạy lại toàn bộ đồ án bằng lệnh gì?**  
🗣️ Dạ cài thư viện theo `requirements.txt` (`Node.js 18+`, `Python 3.10.9`, `RANDOM_SEED = 42`), rồi gõ `4` lệnh này:
```powershell
powershell -ExecutionPolicy Bypass -File scripts/run_cleaning_pipeline.ps1
python scripts/run_eda_and_modeling.py
python scripts/build_dashboard.py
python scripts/experiment_calendar_robustness.py   # (bổ sung Hình 09, ~5 phút)
```

**14.5. ↳ Còn `7` ngày ôn, mỗi ngày hai bạn học sao cho đỡ ngợp?**

| Ngày | Học & hỏi chéo phần nào (`30–60p/ngày`) | Mở kèm |
|---|---|---|
| **Ngày 1** | Vấn đề `1` + `2` + `7` *(đề tài, Kaggle, tách 3 vụ vs lịch, Data Card)* | Slide `1–3` |
| **Ngày 2** | Vấn đề `3` + `5` + `6` *(ghép nguồn, 42 cột + mở 1 dòng, 2 tuyến)* | Terminal chạy `iloc[0]` |
| **Ngày 3** | Vấn đề `4` *(đóng vai vặn nhau thật kỹ chuỗi lịch thời vụ!)* | Hình `04` & [Hình 09](../results/figures/09_calendar_robustness_extended.png) |
| **Ngày 4** | Vấn đề `8` + `9` *(EDA, Simpson, thiếu, 3σ, VIF, chuẩn hóa)* | Slide `4–5`, Dashboard Tab 1 |
| **Ngày 5** | Vấn đề `10` + `11` *(leakage, OLS, so mô hình, `FE+Trend` trên Test)* | Slide `6–9`, Dashboard Tab 2 |
| **Ngày 6** | Vấn đề `12` + `14` + tập Demo `13.9` *(LOYO, Bến Tre, độ nhạy, AI)* | Slide `10–12`, Dashboard Tab 3 |
| **Ngày 7** | Tổng duyệt full `45` phút: `15'` thuyết trình (Vấn đề `13`) + `30'` bốc hỏi xoáy | Full Slide + `B1–B3` + Dashboard |

**14.6. ↳ Trước khi bước lên bảng cần kiểm tra mấy việc gì cuối cùng?**
- [ ] **Tự mở trang Kaggle** `locduke2910/vietnamese-mekong-delta-rice-yield-dataset`, xem lại và chụp màn hình phần mô tả.
- [ ] Chép nguyên thư mục dự án vào **USB + laptop** (chạy offline, khỏi lo Wi-Fi).
- [ ] Mở sẵn `2` tab trình duyệt: **Slide** ([SLIDE_BAO_CAO_DO_AN_SGU.html](SLIDE_BAO_CAO_DO_AN_SGU.html)) và **Dashboard** ([dashboard/index.html](../dashboard/index.html)), để sẵn [Hình 09](../results/figures/09_calendar_robustness_extended.png).
- [ ] Mở sẵn terminal tại `d:\mekong-rice-yield-analysis` lỡ thầy kêu mở `1` dòng CSV (`5.6`).
- [ ] Kiểm tra bản báo cáo in 2 mặt và file nén nộp Classroom.
