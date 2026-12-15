# 06. Đánh giá kết quả và mô hình

| Mục đích | Đánh giá hiệu năng, bất định và rủi ro lâm sàng. Phạm vi: hồi quy logistic có trọng số khảo sát; **không gồm học máy** |
|---|---|
| Chuẩn đầu ra | CLO4, CLO5 |
| Hạn | Nháp M3 (tuần 12); hoàn thiện M4 |

## Hiệu năng

**Chỉ số phù hợp** (độ phân định, điểm Brier, độ nhạy, độ đặc hiệu, PPV, NPV, hiệu chuẩn ngoài mẫu)

Đánh giá ngoài mẫu bằng **thẩm định chéo 5 phần theo 15 tầng khảo sát (5-Fold Cluster-Safe CV)** trong `notebooks/03_inference.ipynb` (lưu tại `reports/model_results_summary.json`):

| Mô hình lồng nhau | Số hệ số | ROC-AUC (có trọng số) | ROC-AUC (không trọng số) | Điểm Brier (có trọng số) | Độ dốc hiệu chuẩn | Hệ số chặn hiệu chuẩn |
|---|---:|---:|---:|---:|---:|---:|
| M1: Tuổi + Giới | 2 | 0,7781 | 0,7907 | 0,1655 | 0,981 | -0,014 |
| M2: Tuyến tính đầy đủ | 7 | 0,8121 | 0,8145 | 0,1535 | 0,961 | -0,031 |
| **M3: Mở rộng bậc hai (Mô hình chính)** | **9** | **0,8128** | **0,8125** | **0,1525** | **0,961** | **-0,029** |
| M4: Bổ sung 2 tương tác | 11 | 0,8131 | 0,8139 | 0,1524 | 0,948 | -0,037 |

Hiệu năng phân loại ngoài mẫu của **Mô hình chính M3** tại hai ngưỡng xác suất lâm sàng:
- **Ngưỡng 28,3% (tỷ lệ hiện mắc nền có trọng số)**: Độ nhạy (`Sensitivity`) = **76,3%**, Độ đặc hiệu (`Specificity`) = **69,5%**, Giá trị tiên đoán dương (`PPV`) = **49,6%**, Giá trị tiên đoán âm (`NPV`) = **88,1%**.
- **Ngưỡng 50,0% (ngưỡng phân loại mặc định)**: Độ nhạy = **45,2%**, Độ đặc hiệu = **88,5%**, PPV = **60,9%**, NPV = **80,4%**.

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

- Mọi tỷ số chênh (OR) của 9 tương phản trong Mô hình chính M3 được báo cáo kèm **khoảng tin cậy 95% theo phương sai Sandwich–Taylor với phân phối $t_{15}$** ($t_{0,975,15} = 2{,}1314$, bậc tự do khảo sát $d = 30 - 15 = 15$), khớp `0,000000` với tham chiếu R `survey` (`reports/table_regression_contrasts.csv`):
  - Tuổi 35 → 45 tuổi: `OR = 2,619` (KTC 95%: `2,217–3,094`, $p < 0{,}0001$)
  - Tuổi 55 → 65 tuổi: `OR = 1,787` (KTC 95%: `1,370–2,331`, $p = 0{,}0003$)
  - BMI 25 → 30 kg/m²: `OR = 1,642` (KTC 95%: `1,472–1,833`, $p < 0{,}0001$)
  - BMI 30 → 35 kg/m²: `OR = 1,516` (KTC 95%: `1,414–1,624`, $p < 0{,}0001$)
  - Giới nam vs nữ: `OR = 1,414` (KTC 95%: `1,117–1,788`, $p = 0{,}0068$)
  - Đái tháo đường có vs không/giáp ranh: `OR = 2,391` (KTC 95%: `1,696–3,371`, $p < 0{,}0001$)
  - Hút thuốc đã bỏ (`OR = 1,040`, KTC 95%: `0,828–1,307`), đang hút (`OR = 1,202`, KTC 95%: `0,922–1,568`) và ít vận động (`OR = 1,241`, KTC 95%: `0,921–1,670`): KTC 95% đều chứa `1,0`.
- **Kiểm chứng phi tham số bằng Cluster Bootstrap 100 lượt trong tầng (`SEED = 42`)** xác nhận độ ổn định của các khoảng tin cậy: Tuổi 35→45: trung vị `2,636` (`2,366–3,010`); BMI 25→30: `1,648` (`1,520–1,773`); Giới nam: `1,436` (`1,205–1,611`); Đái tháo đường: `2,380` (`2,010–3,056`).

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

- **Đa cộng tuyến**: VIF của cả 7 biến giải thích nằm trong khoảng `1,037–1,155` (`<< 5,0`), không có đa cộng tuyến.
- **Tính phi tuyến**: Kiểm định Wald đồng thời 2 số hạng bậc hai cho $F_{\text{adj}}(2, 14) = 5{,}4236$ ($p = 0{,}0180$); đường cong dự đoán của M3 bám sát mô hình trục ghép lập phương tự nhiên 3 nút (Harrell RCS, pseudo-LL `-1724,17` so với `-1724,76`, xem `reports/figures/fig3_nonlinear_curves.png`).
- **Quan sát ảnh hưởng & độ ổn định tầng**: Khoảng cách Cook cực đại $D_{\max} = 0{,}0697 \ll 1{,}0$; bỏ 1% ca có Cook cao nhất không đổi chiều hướng kết luận; chạy Leave-One-Stratum-Out qua cả 15 tầng cho thấy OR Giới nam ổn định trong `[1,325–1,580]` và OR Đái tháo đường trong `[2,154–2,558]`.

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất)

Hiệu chuẩn ngoài mẫu của Mô hình M3 đạt rất tốt trên toàn dải nguy cơ (`reports/figures/fig2_calibration_m3.png`):
- Độ dốc hiệu chuẩn = `0,961` (rất gần mốc lý tưởng `1,000`), hệ số chặn hiệu chuẩn = `-0,029` (rất gần `0,000`), điểm Brier = `0,1525`.
- Qua 10 phân vị xác suất dự đoán ngoài mẫu, tỷ lệ thực tế tăng đơn điệu theo xác suất dự đoán từ phân vị 1 (dự đoán `1,71%` vs thực tế `1,74%`) đến phân vị 10 (dự đoán `76,97%` vs thực tế `81,08%`), chỉ dao động nhẹ ở các phân vị trung gian 5–8 do cỡ mẫu từng phân vị (~381 người) và phương sai cụm khảo sát.

**Hệ quả của sai lầm** (âm tính giả, dương tính giả trong bối cảnh lâm sàng)

- **Âm tính giả (False Negative — bỏ sót người tăng huyết áp)**: Ở ngưỡng 50%, độ nhạy chỉ đạt `45,2%`, bỏ sót hơn một nửa số ca tăng huyết áp, đặc biệt nguy hiểm ở bệnh nhân trẻ hoặc BMI bình thường nhưng có nguy cơ âm thầm → có thể trì hoãn đo huyết áp chuẩn và tăng biến cố tim mạch lâu dài. Do đo huyết áp là thủ thuật rẻ, không xâm lấn, ngưỡng sàng lọc thấp (`28,3%`, độ nhạy `76,3%`, NPV `88,1%`) phù hợp hơn về mặt y tế công cộng.
- **Dương tính giả (False Positive — phân loại nhầm nguy cơ cao)**: Ở ngưỡng 28,3%, PPV = `49,6%` (khoảng một nửa người được gắn cờ sẽ không tăng huyết áp khi đo thực tế). Tuy nhiên hậu quả lâm sàng thấp vì bước kế tiếp chỉ là **đo huyết áp xác nhận lại theo đúng quy chuẩn lâm sàng**, tuyệt đối không kê đơn thuốc chỉ từ xác suất mô hình.

**Giới hạn** (phạm vi không được suy rộng)

- Không áp dụng cho trẻ em/thanh thiếu niên (`< 20` tuổi) hoặc người cao tuổi (`≥ 70` tuổi) do nằm ngoài khung mẫu huấn luyện.
- Không suy rộng trực tiếp xác suất tuyệt đối (calibration intercept) sang quần thể Việt Nam nếu chưa hiệu chuẩn lại (recalibration) theo tỷ lệ hiện mắc nền và cơ cấu dân số địa phương.
- Không thay thế phép đo huyết áp lặp lại nhiều lần hoặc theo dõi huyết áp lưu động 24 giờ (ABPM) để chẩn đoán xác định tăng huyết áp.
