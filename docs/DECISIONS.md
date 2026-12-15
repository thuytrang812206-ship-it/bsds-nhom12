# Quyết định thiết kế của mẫu

Đề cương học phần được ưu tiên khi khác sổ tay dự án.

| Điểm | Quyết định |
|---|---|
| Rubric | Dùng rubric của đề cương; đối chiếu trong `RUBRIC.md` |
| Phạm vi phân tích | Không gồm học máy, học sâu |
| Dữ liệu hạn chế truy cập hoặc nhận diện được | Chỉ commit script và manifest |
| Chế độ repo | Repo công khai theo lựa chọn của nhóm; dữ liệu NHANES thuộc Public Domain |
| Mục không áp dụng | Ghi `Không áp dụng — <lý do>` |
| Thư mục `releases/` | Chỉ chứa ghi chú; gói chính thức có thể dùng thêm GitHub Releases |
| Mốc | M1–M4 ở tuần 4, 8, 12, 15 |
| Đạo đức | Sàng lọc ở M2, đầy đủ ở M4 |
| Sổ tuyên bố | Bắt buộc cỡ hiệu ứng, khoảng tin cậy hoặc mức bằng chứng; p-value chỉ bổ sung |
| Phiên bản phát hành (không bắt buộc) | `v0.5.0` giữa kỳ, `v1.0.0` cuối kỳ |

## Quyết định của nhóm

| STT | Quyết định phân tích | Lý do và bằng chứng |
|---:|---|---|
| 1 | Giữ tiêu chí đang dùng thuốc hạ áp (`med = 1`) trong định nghĩa kết cục chính `hypertension` | Bảo toàn 580 ca đang kiểm soát tốt dưới 140/90 mmHg bằng thuốc; phân tích độ nhạy KB2 chứng minh bỏ thuốc làm OR đái tháo đường tụt sai lệch từ `2,39` xuống `0,89`. |
| 2 | Định tâm `age10 = (RIDAGEYR − 45)/10` và `bmi5 = (BMXBMI − 25)/5` | Giảm cộng tuyến giữa $x$ và $x^2$, giúp hệ số chặn mang ý nghĩa lâm sàng rõ ràng (người 45 tuổi, BMI 25 kg/m²). |
| 3 | Chọn Mô hình 3 (đa thức bậc hai, 9 hệ số) làm mô hình chính thay vì M2 (tuyến tính) và M4 (tương tác) | Kiểm định Wald bậc hai có ý nghĩa ($p = 0{,}0180$), bám sát trục ghép 3 nút (RCS) và giảm Brier; M4 chỉ tăng AUC `+0,0003` nhưng làm độ dốc hiệu chuẩn xa mốc `1,000` hơn (`0,948` vs `0,961`) trên bậc tự do hạn chế `d = 15`. |
| 4 | Không xóa quan sát thật dựa trên đòn bẩy hay khoảng cách Cook | Mọi giá trị Cook đều rất nhỏ ($D_{\max} = 0{,}0697 \ll 1,0$); giữ nguyên mẫu thật để tránh làm đẹp mô hình giả tạo và đối chiếu bằng kịch bản độ nhạy loại 1% ca Cook cao nhất. |
| 5 | Tự cài đặt IRLS và phương sai Sandwich–Taylor trong `src/survey_stats.py` | Đảm bảo minh bạch hoàn toàn công thức toán học và đạt sai lệch `0,000000` trên cả 9 tương phản so với kết quả tham chiếu từ gói R `survey`. |
