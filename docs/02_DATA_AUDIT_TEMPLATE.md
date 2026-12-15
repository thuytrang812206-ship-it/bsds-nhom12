# 02. Kiểm toán dữ liệu

| Mục đích | Đánh giá nguồn gốc, quyền sử dụng và chất lượng trước khi phân tích |
|---|---|
| Chuẩn đầu ra | CLO2 |
| Hạn | M2 (tuần 8) |

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

| Tệp trong kho | Định dạng | Dung lượng | Số bản ghi (N) | Số biến (p) | Vai trò |
|---|---|---:|---:|---:|---|
| `data/processed/nhanes_2017_2018_hypertension_3815.csv` | CSV (UTF-8) | ~347 KB | 3.815 | 19 | Bộ dữ liệu phân tích chính (NHANES 2017–2018) |
| `data/reference_regression_contrasts.csv` | CSV (UTF-8) | ~1,6 KB | 9 | 7 | Bảng 9 tương phản tham chiếu từ R `survey` để kiểm chứng tái lập |
| `data/literature_30_papers.csv` | CSV (UTF-8) | ~32 KB | 30 | 12 | Danh mục hệ thống 30 bài báo đối chiếu (2022–2026) |

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

- **Nguồn chính thức**: Trung tâm Thống kê Y tế Quốc gia Hoa Kỳ (NCHS), Trung tâm Kiểm soát và Phòng ngừa Dịch bệnh Hoa Kỳ (CDC) — Khảo sát Dinh dưỡng và Sức khỏe Quốc gia **NHANES chu kỳ 2017–2018** (`https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?BeginYear=2017`).
- **Quy trình hợp nhất**: Liên kết 7 bảng XPT công khai theo mã `SEQN`: `DEMO_J` (nhân khẩu & biến thiết kế `SDMVSTRA`, `SDMVPSU`, `WTMEC2YR`), `BPX_J` (đo huyết áp), `BPQ_J` (dùng thuốc hạ huyết áp kê đơn), `BMX_J` (nhân trắc `BMXBMI`), `SMQ_J` (hút thuốc), `DIQ_J` (đái tháo đường), `PAQ_J` (hoạt động thể lực).
- **Phân biệt bộ khảo sát**: Mẫu 3.815 bản ghi thuộc khảo sát NHANES Hoa Kỳ (2017–2018), không phải các bộ WHO STEPS của quốc gia khác.

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

Dữ liệu công khai của Chính phủ Liên bang Hoa Kỳ (**U.S. Government Public Domain**, tương đương **CC0 1.0**), không yêu cầu Thỏa thuận Sử dụng Dữ liệu hạn chế (DUA) và **được phép phân phối lại** (`redistributable: true`), đã khai báo kèm mã băm `SHA-256` tại `data/manifest.yml`.

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

CDC/NCHS đã thực hiện ẩn danh hóa toàn diện trước khi phát hành công khai: không có họ tên, địa chỉ, số an sinh xã hội, ngày sinh chính xác hay thông tin địa lý chi tiết; mã `SEQN` là định danh số ngẫu nhiên chỉ dùng để ghép bảng trong cùng chu kỳ; tuổi trên ngưỡng tối đa đã được cắt đỉnh theo quy chuẩn NCHS và mẫu nghiên cứu giới hạn trong khoảng 20–69 tuổi. `TV1` và `TV2` đã kiểm tra lại toàn bộ 19 cột trong `notebooks/01_cleaning.ipynb` và chạy bộ quét tự động `scripts/check_project.py` (mục 6).

## FAIR

**Findable** (định danh, DOI, mô tả)

Dữ liệu có định danh chu kỳ rõ ràng (`NHANES 2017–2018`, tên từng mô-đun `*_J.XPT`) trên cổng chính thức của CDC/NCHS, kèm mã băm `SHA-256` trong `data/manifest.yml` và mô tả đầy đủ trong `README.md`.

**Accessible** (cách truy cập, điều kiện)

Truy cập mở qua giao thức HTTPS tiêu chuẩn trên trang chủ CDC/NCHS không cần đăng nhập hay xin phép đặc biệt; bản CSV phân tích sạch đi kèm script kiểm chứng `data/scripts/01_prepare_nhanes_data.py` ngay trong kho GitHub công khai.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

Lưu trữ bằng định dạng văn bản mở UTF-8 CSV chuẩn RFC 4180; mọi đơn vị đo (`năm`, `kg/m²`, `mmHg`, `MET-phút/tuần`) và quy tắc mã hóa được mô tả đầy đủ, khớp 100% tên cột tại `data/data_dictionary.csv`.

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

Siêu dữ liệu nguồn, giấy phép Public Domain, quy tắc biến đổi biến số và mã nguồn tái lập được ghi rõ trong `data/manifest.yml`, `data/data_dictionary.csv` và `docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md`, cho phép bất kỳ nhóm nghiên cứu nào chạy lại và đối chiếu.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

Kiểm toán trực tiếp trên `n = 3.815` bản ghi trong `notebooks/01_cleaning.ipynb` cho kết quả:
- **18/19 biến có tỷ lệ khuyết 0,00%** (bao gồm toàn bộ biến thiết kế `SDMVSTRA`, `SDMVPSU`, `WTMEC2YR`, biến kết cục `hypertension`, `hypertension130` và toàn bộ 7 biến giải thích trong mô hình hồi quy).
- **1/19 biến (`med`) có 4 ô trống (`0,10%`)**: đây là cơ chế khuyết cấu trúc/MAR theo nhánh hỏi `BPQ020 → BPQ040A → BPQ050A` (người tham gia không chắc chắn hoặc không qua nhánh câu hỏi thuốc) nhưng vẫn có đủ số đo `sbp` và `dbp` để xác định biến kết cục `hypertension` không khuyết. Khi phân tách 3 nhóm cấu thành kết cục ở mức mô tả, 4 bản ghi trống này được mã hóa bảo thủ thành `med = 0` và không làm thay đổi biến kết cục `hypertension` (`1.319` ca) hay `hypertension130` (`1.928` ca).
- Lưu ý ở bước lọc mẫu từ 7 bảng NHANES thô (trước khi tạo tệp sạch 3.815 dòng): loại các cá thể ngoài độ tuổi 20–69 hoặc thiếu bản ghi ở mô-đun khám MEC/huyết áp/BMI/hành vi (phân tích hoàn chỉnh — complete-case analysis), giả định cơ chế MAR có điều kiện trên trọng số khám `WTMEC2YR` đã hiệu chỉnh tỷ lệ không phản hồi của NCHS.

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

- **Khoảng giá trị sinh học**: `RIDAGEYR` (20–69 năm), `BMXBMI` (14,8–84,4 kg/m²), `sbp` (72–234 mmHg), `met_week` (0–58.320 MET-phút/tuần).
- **Giá trị `dbp = 0` mmHg**: kiểm toán phát hiện một số rất ít bản ghi có huyết áp tâm trương trung bình bằng `0` mmHg — đây là hiện tượng kỹ thuật đã được CDC NHANES BPX ghi nhận (âm Korotkoff pha V không mất ở mức 0 mmHg ở một số đối tượng tăng cung lượng tim/xơ cứng mạch). Nhóm **không tự ý xóa bỏ bản ghi thật** để tránh sai lệch chọn mẫu; trạng thái tăng huyết áp của các ca này vẫn xác định hợp lệ qua `sbp` và `med`.
- **Quan sát có trọng số lớn hoặc đòn bẩy cao**: kiểm tra trực tiếp bằng đòn bẩy $h_{ii}$ (cực đại `0,1059`), phần dư Pearson (`50` ca có $|r_P| > 3$), khoảng cách Cook có trọng số (cực đại `0,0697 << 1,0`) và kiểm định độ nhạy cắt trọng số ở phân vị 99% và 95% cũng như loại 1% ca có Cook cao nhất (`n = 3.777`) trong `notebooks/03_inference.ipynb`. Mọi kết luận chính giữ nguyên hoàn toàn.

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

| STT | Quy tắc kiểm tra / làm sạch | Số bản ghi ảnh hưởng | Truy vết mã nguồn |
|---|---|---:|---|
| 1 | Kiểm tra duy nhất `SEQN` và cấu trúc 15 tầng / 30 cụm (`d = 15`) | 0 trùng lặp / 3.815 hợp lệ | `data/scripts/01_prepare_nhanes_data.py`, `notebooks/01_cleaning.ipynb` |
| 2 | Xác minh chuẩn hóa `age10 = (RIDAGEYR − 45)/10` và `bmi5 = (BMXBMI − 25)/5` | Sai số tối đa `0,00e+00` trên 3.815 ca | `notebooks/01_cleaning.ipynb` |
| 3 | Kiểm tra loại trừ lẫn nhau giữa `former` và `current` | 0 xung đột | `notebooks/01_cleaning.ipynb` |
| 4 | Kiểm toán `med` trống theo nhánh hỏi `BPQ050A` | 4 ca (`0,10%`), giữ nguyên kết cục `hypertension` | `notebooks/01_cleaning.ipynb`, `src/survey_stats.py` |
| 5 | Kiểm chứng phân tách kết cục 140/90 (`418 + 580 + 321 = 1.319`) và 130/80 (`1.928`) | 3.815/3.815 khớp hoàn toàn | `notebooks/01_cleaning.ipynb` |
| 6 | Giữ toàn bộ bản ghi thật (không xóa ngoại lai); chạy độ nhạy loại 1% Cook và cắt trọng số 99%/95% | 3.815 giữ trong mô hình chính; 38 ca kiểm chứng ở kịch bản độ nhạy | `notebooks/03_inference.ipynb` |
