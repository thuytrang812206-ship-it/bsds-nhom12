# 05. Kế hoạch phân tích thống kê (SAP)

| Mục đích | Định trước phân tích để tránh p-hacking |
|---|---|
| Chuẩn đầu ra | CLO3, CLO4, CLO5 |
| Hạn | M2 (tuần 8), **trước** phân tích chính thức; thay đổi ghi ở M3 |

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

- **Kết cục chính**: `hypertension` (nhị phân `0/1`, không đơn vị): bằng `1` khi `sbp ≥ 140` mmHg hoặc `dbp ≥ 90` mmHg hoặc đang dùng thuốc hạ huyết áp kê đơn (`med = 1`); bằng `0` trong các trường hợp còn lại.
- **Kết cục độ nhạy**: `hypertension130` (nhị phân `0/1`, theo ngưỡng ACC/AHA 2017: `sbp ≥ 130` hoặc `dbp ≥ 80` mmHg hoặc `med = 1`).

**Biến giải thích và gây nhiễu** (lý do chọn)

Lựa chọn dựa trên cơ sở sinh học–lâm sàng và tổng quan 30 bài báo giai đoạn 2022–2026 (`docs/03_LITERATURE_REVIEW_TEMPLATE.md`):
- **Biến liên tục đã định tâm & chia thang**: `age10 = (RIDAGEYR − 45)/10` (mỗi đơn vị = 10 năm tuổi) và `bmi5 = (BMXBMI − 25)/5` (mỗi đơn vị = 5 kg/m²). Định tâm giúp giảm cộng tuyến mạnh khi thêm bình phương ($x$ và $x^2$) và làm hệ số chặn mang ý nghĩa lâm sàng (người 45 tuổi, BMI 25 kg/m²).
- **Biến nhân khẩu & bệnh đồng mắc**: `male` (nam so với nữ), `diabetes` (tự báo cáo được chẩn đoán đái tháo đường so với không/giáp ranh).
- **Biến hành vi (đồng thời là yếu tố nguy cơ và gây nhiễu lẫn nhau)**: `former` (đã bỏ hút thuốc), `current` (đang hút thuốc; tham chiếu là chưa từng hút), `inactive` (ít hoạt động thể lực `< 600` MET-phút/tuần).

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

1. **Thống kê mô tả có trọng số**: ước lượng tỷ lệ hiện mắc chung và theo phân nhóm bằng trọng số khám `WTMEC2YR`, phương sai tuyến tính hóa Taylor theo 15 tầng (`SDMVSTRA`) và 30 cụm sơ cấp (`SDMVPSU`), bậc tự do khảo sát $d = 30 - 15 = 15$; khoảng tin cậy 95% trên thang logit ($t_{0,975,15} = 2{,}1314$).
2. **Hồi quy logistic nhị phân có trọng số khảo sát**: ước lượng tham số $\hat{\beta}$ bằng tối đa hóa hợp lý cực đại giả qua thuật toán Newton–Raphson / IRLS; tính ma trận hiệp phương sai Sandwich–Taylor; báo cáo tỷ số chênh hiệu chỉnh ($\text{OR} = e^{c^T\hat{\beta}}$), khoảng tin cậy 95% theo phân phối $t_{15}$ và giá trị $p$ hai phía.
3. **Lựa chọn mô hình lồng nhau theo thứ tự định trước**:
   - **Mô hình 1 (M1, 2 hệ số)**: `age10 + male`
   - **Mô hình 2 (M2, 7 hệ số tuyến tính đầy đủ)**: `age10 + male + bmi5 + former + current + diabetes + inactive`
   - **Mô hình 3 (M3, 9 hệ số phi tuyến bậc hai)**: bổ sung `age10² + bmi5²`, kiểm định bằng kiểm định Wald đồng thời hiệu chỉnh $F(2, 14)$.
   - **Mô hình 4 (M4, 11 hệ số tương tác khám phá)**: bổ sung `age10 × male` và `bmi5 × diabetes`.
4. **Đánh giá ngoài mẫu**: Thẩm định chéo 5 phần theo 15 tầng khảo sát (5-Fold Cluster-Safe CV, giữ nguyên cả tầng trong cùng một tập để không rò rỉ cụm) với chỉ số ROC-AUC có trọng số, điểm Brier, độ dốc & hệ số chặn hiệu chuẩn và đồ thị hiệu chuẩn 10 phân vị.

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

- **Tính độc lập theo cụm thiết kế**: các cá thể trong cùng cụm sơ cấp (`SDMVPSU`) có thể tương quan; khắc phục trực tiếp bằng phương sai Sandwich–Taylor theo tầng–cụm và kiểm chứng lại bằng Cluster Bootstrap.
- **Đa cộng tuyến**: kiểm tra bằng hệ số phóng đại phương sai (VIF) trên ma trận 7 biến giải thích (ngưỡng chấp nhận $\text{VIF} < 5{,}0$).
- **Tuyến tính trên thang logit**: kiểm tra bằng mô hình bậc hai (`age10²`, `bmi5²`) kết hợp đối chiếu với hàm trục ghép lập phương tự nhiên 3 nút (Harrell RCS đặt nút tại phân vị 10%, 50%, 90%).
- **Quan sát có ảnh hưởng lớn**: chẩn đoán bằng đòn bẩy $h_{ii}$, phần dư Pearson chuẩn hóa ($|r_P| > 3$), khoảng cách Cook có trọng số (ngưỡng cảnh báo $D_i > 1$) và phân tích bỏ lần lượt từng tầng khảo sát (Leave-One-Stratum-Out qua 15 tầng).

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

- Đây là phân tích thứ cấp trên toàn bộ cỡ mẫu đủ điều kiện của NHANES 2017–2018 (`n = 3.815`, `1.319` ca tăng huyết áp).
- **Quy tắc số biến cố trên mỗi tham số (EPV)**: với mô hình chính M3 (9 hệ số giải thích), $\text{EPV} = 1.319 / 9 = 146{,}6 \gg 10$ (và ngay cả với M4 11 hệ số, $\text{EPV} = 119{,}9$), hoàn toàn đủ lớn để tránh hiện tượng quá khớp (overfitting) tham số.
- **Đánh giá lực kiểm định tiền nghiệm**: với $\alpha = 0{,}05$, tỷ lệ hiện mắc nền $p_0 \approx 0{,}28$ và hiệu ứng thiết kế giả định $\text{DEFF} \approx 1{,}8$ (cỡ mẫu hiệu dụng $n_{\text{eff}} \approx 2.120$), nghiên cứu đạt lực kiểm định $1 - \beta > 0{,}85$ để phát hiện $\text{OR} \ge 1{,}35$ cho biến phơi nhiễm có tỷ lệ 20–50% và $\text{OR} \ge 1{,}60$ cho nhóm đái tháo đường (~13% mẫu).

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

Định trước 6 kịch bản độ nhạy độc lập:
1. Đổi định nghĩa kết cục sang ngưỡng ACC/AHA 2017 (`hypertension130`, 130/80 mmHg hoặc dùng thuốc).
2. Bỏ tiêu chí đang dùng thuốc hạ áp (chỉ xét số đo `sbp ≥ 140` hoặc `dbp ≥ 90`) để đo lường thiên kiến phân loại sai của 580 ca kiểm soát tốt bằng thuốc.
3. Cắt trọng số cực trị ở phân vị 99% và 95%, đồng thời đối chiếu với hồi quy không trọng số.
4. Phân tầng riêng theo giới tính (Nữ `n = 1.969` so với Nam `n = 1.846`).
5. Phân tầng riêng theo nhóm tuổi (`20–44` tuổi `n = 1.722` so với `45–69` tuổi `n = 2.093`).
6. Tái lấy mẫu cụm có hoàn lại trong từng tầng (100 lượt Cluster Bootstrap, `SEED = 42`) để kiểm chứng khoảng tin cậy phi tham số mà không cần giả định chuẩn tiệm cận.

**Đa so sánh** (cách kiểm soát)

- Nhóm tách bạch rõ ràng giữa **kiểm định chính có định trước** (9 tương phản của mô hình M3 và kiểm định Wald đồng thời 2 bậc tự do cho tính phi tuyến) với **các phân tích tương tác/phân tầng khám phá**.
- Việc dùng kiểm định Wald đồng thời ($k = 2$) trước khi diễn giải riêng lẻ số hạng bậc hai hoặc tương tác giúp kiểm soát sai lầm loại I ở mức họ giả thuyết; ngoài ra mọi kết quả đều diễn giải theo cỡ hiệu ứng (OR) và khoảng tin cậy 95% thay vì chỉ dựa vào ngưỡng $p < 0{,}05$.

## Thay đổi so với kế hoạch

**Thay đổi và lý do** (ngày, nội dung, lý do; không sửa đè kế hoạch cũ)

- **Tuần 9 (M3)**: Sau khi kiểm định Wald đồng thời xác nhận tính phi tuyến có ý nghĩa thống kê ($F_{\text{adj}}(2, 14) = 5{,}4236, p = 0{,}0180$) và đối chiếu cho thấy đa thức bậc hai bám sát đường cong hàm trục ghép 3 nút (RCS, pseudo-LL `-1724,17` so với `-1725,59`), nhóm chọn **Mô hình 3 (bậc hai, 9 hệ số)** làm mô hình chính thay cho mô hình tuyến tính M2.
- **Tuần 10 (M3)**: Mặc dù tương tác `Tuổi × Giới` trong Mô hình 4 có ý nghĩa thống kê ($p = 0{,}0011$), thẩm định chéo 5 phần cho thấy M4 chỉ tăng ROC-AUC rất nhỏ (`0,8131` so với `0,8128`) trong khi độ dốc hiệu chuẩn xa mốc lý tưởng `1,000` hơn (`0,948` so với `0,961`) và tiêu tốn thêm bậc tự do trên $d = 15$; vì vậy giữ M3 làm mô hình báo cáo chính và trình bày M4 cùng phân tầng theo giới/tuổi ở phần phân tích độ nhạy.
