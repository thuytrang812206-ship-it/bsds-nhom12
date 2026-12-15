# 08. Tổng kết và bài học

| Mục đích | Nhìn lại quá trình |
|---|---|
| Chuẩn đầu ra | CLO6, CLO7 |
| Hạn | M4 (tuần 15) |

## Phản tư

**Khó khăn và cách vượt qua** (ví dụ cụ thể)

1. **Sai lệch lớn khi thử chạy hồi quy logistic thông thường (không trọng số) và khi quên tiêu chí thuốc**: Ở giai đoạn đầu (Tuần 6–7), khi chạy thử mô hình không trọng số, nhóm thấy tỷ lệ hiện mắc thô (`34,57%`) lệch xa tỷ lệ có trọng số (`28,27%`) và OR của đái tháo đường tụt từ `2,39` xuống `1,59`. Tương tự, khi thử định nghĩa kết cục chỉ theo huyết áp đo tại khám mà bỏ qua `580` người đang kiểm soát tốt bằng thuốc, OR của đái tháo đường tụt sai lệch xuống `0,89` ($p = 0{,}61$) — một sai lầm nghiêm trọng về mặt dịch tễ. Nhóm khắc phục bằng cách cài đặt đầy đủ thuật toán IRLS có trọng số và hiệp phương sai Sandwich–Taylor theo 15 tầng–30 cụm (`src/survey_stats.py`) và chứng minh khớp tuyệt đối (`sai lệch = 0,000000`) với kết quả từ gói R `survey`.
2. **Kiểm toán dữ liệu thực tế thay vì tin giả định "0 ô khuyết"**: Khi viết script kiểm toán tự động trên tệp CSV xuất từ Excel, nhóm phát hiện `4` bản ghi trống ở cột `med` (`0,10%`, do nhánh hỏi NHANES `BPQ050A`) và `5` bản ghi có `dbp = 0` mmHg (âm Korotkoff pha V đã biết trong NHANES BPX). Nhóm đã xử lý minh bạch trong `notebooks/01_cleaning.ipynb` và ghi nhận đầy đủ trong `docs/02_DATA_AUDIT_TEMPLATE.md`.
3. **Kiểm chứng DOI trực tuyến trên 30 bài báo**: Khi chạy bộ kiểm tra DOI tự động (`check_dois`) qua Crossref API, nhóm phát hiện 2 liên kết DOI từ nhà xuất bản nhỏ trong danh mục ban đầu không tồn tại trên Crossref (`404`). Nhóm đã rà soát lại toàn bộ 30 bài, giữ 23 DOI đã xác minh hợp lệ 100% và dẫn nguồn PubMed/Open-Access minh bạch cho 7 bài còn lại.

**Quyết định sẽ làm khác** (và lý do)

- **Thiết lập cấu trúc kho Git chuẩn hóa ngay từ Tuần 1**: Trong quá trình học, nhóm lưu mã nguồn theo từng tuần rời rạc trên máy cá nhân với đường dẫn tuyệt đối trước khi tái cấu trúc vào mẫu `bsds-project-template`. Nếu áp dụng ngay từ đầu với `src/paths.py`, `data/scripts/` và `run.py check`, nhóm sẽ tiết kiệm đáng kể công sức tổng hợp cuối kỳ và có lịch sử commit/PR phản ánh tiến độ từng mốc rõ ràng hơn.
- **Thu thập thêm các yếu tố lâm sàng–xã hội bổ sung từ NHANES**: Trong chu kỳ sau, nên mở rộng thêm các biến như vòng eo (`BMXWAIST`), khẩu phần natri (`DR1TSODI`), mức lọc cầu thận ước tính (`eGFR`) và yếu tố kinh tế–xã hội (thu nhập/học vấn) ngay từ bước trích xuất XPT để giảm sai lệch do biến gây nhiễu chưa quan sát.

**Hướng phát triển** (dữ liệu, phân tích, ứng dụng)

- **Về dữ liệu**: Gộp nhiều chu kỳ NHANES liên tiếp (2015–2023) để tăng bậc tự do khảo sát ($d > 30$), giúp kiểm định ổn định hơn các số hạng tương tác bậc cao và phân nhóm dân cư nhỏ.
- **Về kiểm chứng ngoại lai (External Validation)**: Hiệu chuẩn lại (recalibrate) và kiểm chứng mô hình trên bộ dữ liệu khảo sát cộng đồng Việt Nam (ví dụ WHO STEPS Việt Nam) để đánh giá khả năng chuyển giao thực tế vào hệ thống y tế cơ sở.
- **Về giáo dục & khoa học mở**: Đóng gói toàn bộ quy trình `src/survey_stats.py` + 3 notebook làm nghiên cứu tình huống (Case Study) minh họa cách triển khai hồi quy logistic có trọng số khảo sát phức hợp từ công thức toán học gốc.
