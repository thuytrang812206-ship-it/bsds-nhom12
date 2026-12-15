# Báo cáo cuối: Phân tích các yếu tố nguy cơ liên quan đến tăng huyết áp bằng hồi quy logistic nhị phân (NHANES 2017–2018)

## Tóm tắt
Nghiên cứu phân tích mối liên quan giữa 6 nhóm yếu tố nguy cơ lâm sàng–hành vi với tình trạng hiện mắc tăng huyết áp trên mẫu `n = 3.815` người trưởng thành từ 20 đến 69 tuổi thuộc Khảo sát Dinh dưỡng và Sức khỏe Quốc gia Hoa Kỳ (**CDC/NCHS NHANES 2017–2018**), tôn trọng đầy đủ thiết kế lấy mẫu phân tầng–cụm phức hợp (15 tầng `SDMVSTRA`, 30 cụm sơ cấp `SDMVPSU`, bậc tự do $d = 15$, trọng số khám `WTMEC2YR`). Tỷ lệ hiện mắc tăng huyết áp có trọng số theo ngưỡng chính ($\ge 140/90$ mmHg hoặc đang dùng thuốc hạ áp kê đơn) đạt **28,27%** (KTC 95%: `25,00%–31,78%`; bao gồm `580` ca kiểm soát tốt bằng thuốc), trong khi theo ngưỡng ACC/AHA 2017 ($\ge 130/80$ mmHg hoặc dùng thuốc) đạt **44,60%** (KTC 95%: `41,59%–47,64%`). Kiểm định Wald đồng thời xác nhận dạng hàm phi tuyến bậc hai cho tuổi và BMI có ý nghĩa thống kê ($F_{\text{adj}}(2, 14) = 5{,}4236, p = 0{,}0180$) và bám sát hàm trục ghép lập phương tự nhiên 3 nút (RCS). Mô hình chính bậc hai (M3, 9 hệ số) xác định 4 yếu tố liên quan độc lập vững chắc: **tuổi** (`OR 35→45 = 2,619`, KTC 95%: `2,217–3,094`; `OR 55→65 = 1,787`, `1,370–2,331`), **BMI** (`OR 25→30 = 1,642`, `1,472–1,833`; `OR 30→35 = 1,516`, `1,414–1,624`), **đái tháo đường** (`OR = 2,391`, `1,696–3,371`) và **giới tính nam** (`OR = 1,414`, `1,117–1,788`). Thẩm định chéo 5 phần theo 15 tầng cho ROC-AUC có trọng số **0,8128**, điểm Brier **0,1525** và độ dốc hiệu chuẩn **0,961**. Sáu kịch bản phân tích độ nhạy và 100 lượt Cluster Bootstrap khẳng định độ vững của 4 yếu tố cốt lõi, đồng thời chứng minh hậu quả nghiêm trọng nếu bỏ tiêu chí dùng thuốc (OR đái tháo đường tụt từ `2,391` xuống `0,886`) hoặc bỏ trọng số khảo sát (`2,391` xuống `1,588`). Toàn bộ mã nguồn Python tự cài đặt tái lập khớp tuyệt đối (sai lệch `0,000000`) với bảng tham chiếu R `survey`.

## Đặt vấn đề
Tăng huyết áp là nguyên nhân hàng đầu góp phần vào gánh nặng bệnh tim mạch và tử vong sớm trên toàn cầu cũng như tại Việt Nam, nơi tỷ lệ hiện mắc ở người trưởng thành dao động từ 26,4% trên toàn quốc (WHO STEPS 2021) đến 32,24% tại Hà Nội và tỷ lệ chưa được phát hiện trong cộng đồng còn rất cao. Tuy nhiên, nhiều phân tích cắt ngang áp dụng hồi quy logistic nhị phân thường bỏ qua ba điểm then chốt: (1) cấu trúc thiết kế khảo sát phức hợp (trọng số, phân tầng, cụm sơ cấp); (2) bản chất phi tuyến của tuổi và BMI trên thang logit; và (3) sự hiện diện của nhóm bệnh nhân đang kiểm soát huyết áp tốt dưới ngưỡng 140/90 mmHg nhờ dùng thuốc hạ áp kê đơn.

Nghiên cứu này đặt mục tiêu định lượng mối liên quan độc lập có trọng số khảo sát của tuổi, BMI, giới tính, hút thuốc, đái tháo đường và hoạt động thể lực với tình trạng tăng huyết áp ở người trưởng thành 20–69 tuổi (NHANES 2017–2018), kiểm định dạng hàm phi tuyến, đánh giá phân định–hiệu chuẩn ngoài mẫu và kiểm chứng độ vững qua 6 kịch bản độ nhạy trong một quy trình mã nguồn mở tái lập 100%.

## Phương pháp
- **Thiết kế và nguồn dữ liệu**: Nghiên cứu cắt ngang thứ cấp trên dữ liệu công khai (Public Domain) CDC/NCHS NHANES 2017–2018 hợp nhất từ 7 bảng (`DEMO_J`, `BPX_J`, `BPQ_J`, `BMX_J`, `SMQ_J`, `DIQ_J`, `PAQ_J`). Mẫu phân tích gồm `n = 3.815` cá thể (20–69 tuổi), 19 biến (`data/processed/nhanes_2017_2018_hypertension_3815.csv`), 15 tầng (`SDMVSTRA`), 30 cụm (`SDMVPSU`, bậc tự do $d = 15$), tổng trọng số `WTMEC2YR = 185.320.941`.
- **Biến số**: Kết cục chính `hypertension = 1` nếu `sbp ≥ 140` hoặc `dbp ≥ 90` mmHg hoặc đang dùng thuốc hạ áp (`med = 1`); kết cục độ nhạy `hypertension130` theo ngưỡng `130/80` mmHg. Biến liên tục được định tâm và chia thang: `age10 = (RIDAGEYR − 45)/10` và `bmi5 = (BMXBMI − 25)/5`; các biến nhị phân gồm `male`, `former`, `current` (tham chiếu: chưa từng hút), `diabetes` (tham chiếu: không/giáp ranh) và `inactive` (`met_week < 600` MET-phút/tuần).
- **Phân tích thống kê**: Kế hoạch phân tích được khóa trước tại `docs/05_STATISTICAL_ANALYSIS_PLAN.md`. Tỷ lệ hiện mắc và sai số chuẩn ước lượng bằng tuyến tính hóa Taylor (KTC 95% trên thang logit theo $t_{15}$). Bốn mô hình hồi quy logistic nhị phân lồng nhau (M1: 2 hệ số; M2: 7 hệ số tuyến tính; M3: 9 hệ số bậc hai; M4: 11 hệ số tương tác) được khớp bằng thuật toán Newton–Raphson / IRLS với ma trận hiệp phương sai Sandwich–Taylor (`src/survey_stats.py`). Giả định kiểm tra bằng VIF, kiểm định Wald đồng thời hiệu chỉnh $F(2, 14)$, đối chiếu trục ghép 3 nút (Harrell RCS), đòn bẩy, khoảng cách Cook và Leave-One-Stratum-Out (15 tầng). Dự đoán ngoài mẫu thẩm định bằng 5-Fold Cluster-Safe CV chia theo tầng (`SEED = 42`). Sáu kịch bản độ nhạy gồm: ngưỡng 130/80, bỏ tiêu chí thuốc, cắt trọng số 99%/95% & không trọng số, phân tầng giới tính, phân tầng tuổi và 100 lượt Cluster Bootstrap.

## Kết quả
### 1. Kiểm toán dữ liệu và đặc điểm nền có trọng số
Kiểm toán (`notebooks/01_cleaning.ipynb`, `reports/audit_summary.json`) xác nhận 0 mã `SEQN` trùng lặp, 18/19 cột không khuyết, cột `med` có 4 ô trống (`0,10%` theo nhánh hỏi `BPQ050A`, không làm khuyết kết cục) và 5 bản ghi có `dbp = 0` mmHg (hiện tượng Korotkoff V được giữ nguyên). Trong `1.319` ca tăng huyết áp ngưỡng 140/90 (`34,57%` thô), có `418` ca huyết áp $\ge 140/90$ không dùng thuốc, `580` ca huyết áp $< 140/90$ đang kiểm soát bằng thuốc và `321` ca huyết áp $\ge 140/90$ dù đang dùng thuốc.

Tỷ lệ hiện mắc có trọng số đạt **28,27%** (KTC 95%: `25,00%–31,78%`) ở ngưỡng 140/90 và **44,60%** (`41,59%–47,64%`) ở ngưỡng 130/80 (`reports/table_eda_subgroups.csv`). Tỷ lệ tăng mạnh theo tuổi từ `2,92%` (20–29 tuổi) lên `55,81%` (60–69 tuổi), tăng theo BMI từ `12,98%` (`< 25`) lên `43,28%` (`≥ 35`), cao hơn ở nam (`30,67%`) so với nữ (`25,90%`) và đặc biệt cao ở người đái tháo đường (`66,36%`) so với không đái tháo đường (`24,58%`). Toàn bộ VIF nằm trong `[1,037–1,155]` ($\ll 5{,}0$), không có đa cộng tuyến; $\text{EPV} = 146{,}6$ cho mô hình chính.

### 2. Mô hình hồi quy logistic đa biến bậc hai (M3) và kiểm chứng R `survey`
Kiểm định Wald đồng thời hai số hạng bậc hai (`age10²`, `bmi5²`) có ý nghĩa thống kê ($\chi^2 = 11{,}622, F_{\text{adj}}(2, 14) = 5{,}4236, p = 0{,}0180$), với log-hợp lý giả `-1724,17` tương đương hàm trục ghép 3 nút RCS (`-1724,76`). Bảng dưới tổng hợp 9 tỷ số chênh tương phản có điều kiện của Mô hình M3 (`reports/table_regression_contrasts.csv`), khớp tuyệt đối `0,000000` với bảng tham chiếu R `survey`:

| Yếu tố / Tương phản | OR hiệu chỉnh | KTC 95% | Giá trị p | Kết luận |
|---|---:|---|---:|---|
| Tuổi: 35 → 45 tuổi | **2,6194** | 2,2172 – 3,0944 | < 0,0001 | Liên quan dương mạnh (độ dốc cao) |
| Tuổi: 55 → 65 tuổi | **1,7870** | 1,3700 – 2,3309 | 0,0003 | Liên quan dương (giảm tốc nhẹ ở tuổi cao) |
| BMI: 25 → 30 kg/m² | **1,6422** | 1,4715 – 1,8327 | < 0,0001 | Liên quan dương mạnh |
| BMI: 30 → 35 kg/m² | **1,5155** | 1,4140 – 1,6242 | < 0,0001 | Liên quan dương vững chắc |
| Giới: Nam so với Nữ | **1,4135** | 1,1174 – 1,7882 | 0,0068 | Nam có odds cao hơn có ý nghĩa |
| Đái tháo đường: Có vs Không/giáp ranh | **2,3911** | 1,6962 – 3,3706 | < 0,0001 | Bệnh đồng mắc liên quan mạnh nhất |
| Hút thuốc: Đã bỏ vs Chưa từng hút | 1,0400 | 0,8276 – 1,3069 | 0,7196 | Chưa thấy bằng chứng sau hiệu chỉnh tuổi |
| Hút thuốc: Đang hút vs Chưa từng hút | 1,2019 | 0,9215 – 1,5678 | 0,1608 | KTC 95% chứa 1,0 |
| Ít hoạt động thể lực (<600 MET) | 1,2405 | 0,9212 – 1,6704 | 0,1435 | KTC 95% chứa 1,0 |

Khoảng cách Cook có trọng số cực đại đạt $D_{\max} = 0{,}0697 \ll 1{,}0$; bỏ lần lượt từng tầng trong 15 tầng (LOSO) giữ OR Giới nam trong `[1,325–1,580]` và OR Đái tháo đường trong `[2,154–2,558]`.

### 3. Hiệu năng ngoài mẫu và phân tích độ nhạy
Trong thẩm định chéo 5 phần theo 15 tầng (`reports/model_results_summary.json`), Mô hình M3 đạt **ROC-AUC có trọng số = 0,8128** (tăng rõ rệt so với M1 `0,7781`), **điểm Brier = 0,1525**, **độ dốc hiệu chuẩn = 0,961** và **hệ số chặn hiệu chuẩn = -0,029**. Mô hình M4 bổ sung 2 tương tác chỉ tăng AUC thêm `+0,0003` (`0,8131`) nhưng đẩy độ dốc hiệu chuẩn xa `1,000` hơn (`0,948`), do đó M3 là lựa chọn tối ưu theo nguyên tắc gọn nhẹ. Tại ngưỡng sàng lọc 28,3%, M3 đạt độ nhạy **76,3%**, độ đặc hiệu **69,5%**, PPV **49,6%** và NPV **88,1%** (so với ngưỡng 50%: độ nhạy `45,2%`, độ đặc hiệu `88,5%`).

Phân tích độ nhạy khẳng định: (1) đổi sang ngưỡng 130/80 giữ vững cả 4 yếu tố chính (`Age 35→45 = 1,954`, `BMI 25→30 = 1,531`, `Nam = 1,999`, `ĐTĐ = 2,433`); (2) **bỏ tiêu chí thuốc** làm OR đái tháo đường sụp đổ từ `2,391` xuống `0,886` do xếp nhầm 580 ca kiểm soát tốt bằng thuốc thành không bệnh; (3) bỏ trọng số kéo OR đái tháo đường lệch về `1,588`, còn cắt trọng số 99% gần như không đổi (`2,344`); (4) Cluster Bootstrap 100 lượt xác nhận khoảng tin cậy chặt (`ĐTĐ` trung vị `2,380`, `2,010–3,056`).

## Bàn luận
Kết quả của nhóm thống nhất cao về chiều hướng với các khảo sát quốc gia gần đây tại Anh, Canada, Trung Quốc và Việt Nam (WHO STEPS 2021 và Hà Nội 2025): tuổi cao, thừa cân/béo phì, giới nam và đái tháo đường là 4 trụ cột nguy cơ nhất quán nhất của tăng huyết áp. Đáng chú ý, việc đã bỏ hút thuốc có `OR thô = 1,598` ($p = 0{,}004$) nhưng giảm về `1,040` ($p = 0{,}72$) khi hiệu chỉnh đa biến minh họa rõ hiện tượng **gây nhiễu theo tuổi và ngược chiều nhân quả** (người lớn tuổi hoặc mới được chẩn đoán tăng huyết áp thường bỏ thuốc theo lời khuyên bác sĩ).

Về giới hạn, thiết kế cắt ngang không cho phép suy diễn nhân quả; tỷ lệ hiện mắc nền 28,27% của dân số Hoa Kỳ không thể suy rộng trực tiếp sang Việt Nam khi chưa hiệu chuẩn lại; huyết áp đo tại một buổi khám duy nhất và các biến hành vi/đái tháo đường là tự báo cáo. Về đạo đức và an toàn, dữ liệu NHANES đã ẩn danh hoàn toàn theo chuẩn NCHS ERB; mô hình chỉ đóng vai trò công cụ hỗ trợ sàng lọc ban đầu (ưu tiên đo huyết áp) dưới sự giám sát của nhân viên y tế, không thay thế chẩn đoán lâm sàng.

## Tài liệu tham khảo
1. Hoang MV et al. (2026). Hypertension and its association with behavioral risk factors for non-communicable diseases: insights from the 2021 Vietnam WHO STEPS survey. *BMC Research Notes*. DOI: `10.1186/s13104-026-07909-0`
2. Hanh HD et al. (2026). Hypertension prevalence and related factors on 18–69 years old people in Ha Noi city in 2024. *Tạp chí Y học Cộng đồng*. DOI: `10.52163/yhc.v67i7.5891`
3. Nguyen Thi Thi Tho et al. (2023). Prevalence of undiagnosed hyperglycemia and hypertension among middle-aged adults in Vietnam: A community-based study. *Clinical Epidemiology and Global Health*. DOI: `10.1016/j.cegh.2023.101496`
4. Nguyen PH et al. (2024). Lifestyle practices and associated factors among adults with hypertension: Conquering Hypertension in Vietnam. *PLOS ONE*. DOI: `10.1371/journal.pone.0303354`
5. Liu W et al. (2026). Hypertension prevalence, detection, treatment and control among 1.4 million adults in England: Our Future Health study 2022–2025. *BMJ Public Health*. DOI: `10.1136/bmjph-2025-004815`
6. Utuk OJ et al. (2026). Clinical, Behavioral, and Sociodemographic Factors Associated With Self-Reported High Blood Pressure Among Canadian Adults (CCHS 2022). *Cureus*. DOI: `10.7759/cureus.117206`
7. Zhang X, Wu J. (2025). Temporal trends and relevant factors of hypertension in China: national surveys 2002–2019. *Blood Pressure*. DOI: `10.1080/08037051.2025.2468172`
8. Nasser SM et al. (2025). Prevalence and associated factors of hypertension: a cross-sectional study in Riyadh, Saudi Arabia. *BMC Health Services Research*. DOI: `10.1186/s12913-025-12481-7`
9. Mekonene M et al. (2023). Epidemiology of hypertension among adults in Addis Ababa, Ethiopia. *Preventive Medicine Reports*. DOI: `10.1016/j.pmedr.2023.102159`
10. Sakboonyarat B et al. (2025). Clinical Epidemiology of Hypertension in Rural Thailand: A Nationwide Cross-Sectional Study. *Global Heart*. DOI: `10.5334/gh.1515`
11. Asmar I et al. (2025). Prevalence, awareness, and risk factors affecting hypertension according to 2017 ACC/AHA guidelines. *Journal of Hypertension*. DOI: `10.1097/HJH.0000000000004089`
12. Ranjan A et al. (2025). Prevalence and factors associated with hypertension in rural areas of Patna District in Bihar, India. *BMC Public Health*. DOI: `10.1186/s12889-025-23198-x`
