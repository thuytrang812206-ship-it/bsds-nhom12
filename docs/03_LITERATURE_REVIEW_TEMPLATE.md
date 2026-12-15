# 03. Tổng quan y văn

| Mục đích | Tổng hợp bằng chứng với trích dẫn đã kiểm chứng |
|---|---|
| Chuẩn đầu ra | CLO1, CLO7 |
| Hạn | M2 (tuần 8) |

## Tìm kiếm

**Chiến lược tìm kiếm** (từ khoá, toán tử Boolean, cơ sở dữ liệu, ngày tìm)

- **Cơ sở dữ liệu truy xuất**: PubMed, PubMed Central (PMC), Crossref, ScienceDirect, BMJ Open/BMJ Public Health, PLOS ONE, Springer Nature (BMC Public Health / Journal of Human Hypertension) và Tạp chí Y học Cộng đồng (Việt Nam).
- **Truy vấn Boolean chính**: `("hypertension"[Title/Abstract] OR "high blood pressure"[Title/Abstract]) AND ("logistic regression"[Title/Abstract] OR "risk factors"[Title/Abstract] OR "prevalence"[Title/Abstract]) AND ("adults"[Title/Abstract] OR "NHANES"[Title/Abstract] OR "STEPS"[Title/Abstract] OR "Vietnam"[Title/Abstract])`.
- **Giới hạn thời gian và lọc bài**: xuất bản trong giai đoạn **2022–2026**, nghiên cứu định lượng trên người trưởng thành có báo cáo tỷ lệ hiện mắc hoặc yếu tố liên quan bằng hồi quy logistic / phân tích có trọng số khảo sát. Chọn lọc cuối cùng **30 bài báo** (gồm 2 bài năm 2022, 7 bài năm 2023, 5 bài năm 2024, 10 bài năm 2025, 6 bài năm 2026), lưu chi tiết 12 trường thông tin tại `data/literature_30_papers.csv`.

**Công cụ AI đã dùng** (công cụ, mục đích; ghi vào prompts/)

Nhóm sẽ cập nhật đầy đủ chi tiết công cụ và lịch sử hội thoại AI tại `docs/AI_USAGE_DECLARATION.md` và `prompts/PROMPT_LOG.md`. Toàn bộ 30 bài báo và các DOI trong ma trận dưới đây đều được mở nguồn gốc và kiểm chứng tự động qua API Crossref / `doi.org`.

**Cách kiểm chứng trích dẫn** (đối chiếu thủ công tác giả, năm, DOI, số liệu gốc)

Mỗi bài báo đều được đối chiếu tên tác giả, năm xuất bản, cỡ mẫu, thiết kế nghiên cứu, mô hình thống kê và liên kết nguồn gốc (DOI Crossref hoặc PubMed/PMC/Open-Access PDF). Trong 30 bài, **23 bài có DOI đã được xác minh tồn tại trực tiếp qua Crossref / `doi.org`**, 5 bài truy cập trực tiếp qua PubMed/PMC (`PMID`/`PMCID`) và 2 bài truy cập qua trang tạp chí mở (không đăng ký Crossref DOI). Các số liệu cần thận trọng ở tóm tắt (ví dụ bài #1, #11, #16) đều được ghi chú rõ hạn chế thay vì trích dẫn máy móc.

## Bằng chứng

**Ma trận bằng chứng** (bảng: Tác giả/Năm, Thiết kế, Cỡ mẫu, Phương pháp, Kết quả chính, Hạn chế, DOI / Nguồn xác minh)

| STT | Tác giả / Năm | Thiết kế | Cỡ mẫu | Phương pháp | Kết quả chính | Hạn chế | DOI / Nguồn đã kiểm chứng |
|---:|---|---|---:|---|---|---|---|
| 1 | Adjei AK et al. (2022) | Cắt ngang | Không nêu rõ trong tóm tắt | Hồi quy logistic nhị phân | Tuổi cao, chủng tộc, giới, hút thuốc và béo phì liên quan với huyết áp cao | Thiếu chi tiết khung mẫu trong tóm tắt | Open Access PDF (`hilarispublisher.com`; không đăng ký Crossref DOI) |
| 2 | Peng et al. (2022) | Cắt ngang (Trung Quốc) | 232 nữ di cư (18–45t) | Hồi quy logistic | Tỷ lệ 27,2%; ít vận động, thừa cân/béo phì liên quan huyết áp cao | Cỡ mẫu nhỏ, một nhóm dân cư đặc thù | PubMed PMID 35535240 (`PMC9078134`) |
| 3 | Solomon M et al. (2023) | Cắt ngang cộng đồng (Ethiopia) | 635 | Hồi quy logistic đa biến | Hiện mắc 22,0%; tuổi cao, tiền sử gia đình, hút thuốc liên quan độc lập | Thiết kế cắt ngang tại một vùng | `10.1177/23779608231153473` |
| 4 | Istyanto F. (2023) | Bệnh–chứng 1:2 (Indonesia) | 225 | Hồi quy logistic nhị phân; Omnibus | Stress, ngủ kém, tiền sử gia đình tăng odds; vận động & rau quả giảm odds | Mẫu bệnh viện nhỏ | Tạp chí mở `kujkm` (không đăng ký Crossref DOI) |
| 5 | Mekonene M et al. (2023) | Cắt ngang (Ethiopia) | 600 (18–64t) | Logistic hỗn hợp đa mức | 22,1% (JNC7) và 47,8% (AHA 2017); tuổi, nam, béo phì, béo bụng độc lập | Mẫu đô thị đơn điểm | `10.1016/j.pmedr.2023.102159` |
| 6 | Nguyen Thi Thi Tho et al. (2023) | Cắt ngang cộng đồng (Ba Vì, Việt Nam) | 1.814 (≥40t) | Mô tả & phân tích yếu tố liên quan | 40,0% THA chưa phát hiện; nam (52,8%) cao hơn nữ (33,9%) | Chỉ gồm người chưa từng tự báo cáo chẩn đoán | `10.1016/j.cegh.2023.101496` |
| 7 | Gu J et al. (2023) | Cắt ngang (Ganzhou, Trung Quốc) | 7.430 (≥18t) | Logistic đơn biến & đa biến | Hiện mắc 28,5%; tuổi, nam, tiền sử gia đình, BMI/vòng eo cao tăng odds | Cắt ngang địa phương | PubMed PMID 37841509 |
| 8 | Kherameh Cohort Baseline (2023) | Đoàn hệ nền (Iran) | 10.663 (40–70t) | Hồi quy logistic | Hiện mắc 27,7%; đái tháo đường và bệnh mạn liên quan nhận biết/điều trị | Giới hạn độ tuổi 40–70 | `10.18502/jthc.v18i2.13319` |
| 9 | Myanmar HTN Control Study (2023) | Cắt ngang cơ sở y tế (Myanmar) | 410 bệnh nhân THA | Logistic đa biến | Điều trị 48,1%, kiểm soát 20,5%; tuổi, học vấn, bệnh đồng mắc liên quan | Mẫu tại cơ sở y tế, không đại diện cộng đồng | `10.1093/inthealth/ihac047` |
| 10 | Nguyen PH et al. (2024) | Cắt ngang cộng đồng (Việt Nam) | 671 người THA | Logistic đa biến | Nam giới và THA độ III có odds hành vi nguy cơ cao hơn; học vấn cao bảo vệ | Chỉ phân tích nhóm đã mắc THA | `10.1371/journal.pone.0303354` |
| 11 | Solela G et al. (2024) | Cắt ngang bệnh viện (Ethiopia) | 301 | Hồi quy logistic | 36,2% phát hiện mới; nam, ít vận động, BMI cao liên quan | Sàng lọc cơ hội tại bệnh viện | `10.1186/s12872-024-04171-9` |
| 12 | Worku AD & Gessese AW (2024) | Cắt ngang 3 bệnh viện (Ethiopia) | 408 bệnh nhân THA | Hồi quy logistic | 66,2% chưa kiểm soát; tuổi ≥60, thừa cân, bệnh đồng mắc, không tuân thủ thuốc | Mẫu bệnh viện công | `10.1371/journal.pone.0316461` |
| 13 | Tianjin Coastal Study (2024) | Cắt ngang (Trung Quốc) | 6.305 (35–75t) | Logistic đa biến | Hiện mắc 49,8%; tuổi 65–75 và béo phì liên quan mạnh nhất | Quần thể ven biển cao tuổi hơn | `10.1097/MD.0000000000038676` |
| 14 | 46-LMIC Multi-country Study (2024) | Cắt ngang đa quốc gia có trọng số | 179.535 | Trọng số khảo sát, PAR% | Hiện mắc có trọng số 26,7%; béo phì đóng góp PAR% lớn nhất (38,2%) | Khác biệt đo lường giữa các khảo sát quốc gia | PubMed PMID 38784988 |
| 15 | Ranjan A et al. (2025a) | Cắt ngang cụm 2 giai đoạn (Ấn Độ) | 840 | Logistic đa biến có xét cụm/trọng số | Tỷ lệ có trọng số 24,55%; tuổi, béo phì, ăn mặn >5g/ngày, thuốc lá nhai | Phạm vi nông thôn một huyện | `10.1186/s12889-025-23198-x` |
| 16 | Ranjan A et al. (2025b) | Cắt ngang ngoại trú (Ấn Độ) | 416 | Logistic đa biến (AOR) | Tiền sử gia đình, hút thuốc, bệnh đồng mắc liên quan THA | Mẫu ngoại trú tim mạch; cần thận trọng một KTC rộng | `10.1186/s12982-025-00547-0` |
| 17 | Olufayo OE et al. (2025) | Cắt ngang cộng đồng (Nigeria) | 3.635 | Hồi quy yếu tố liên quan | Hiện mắc chung 24,8% (khu ổ chuột 29,4%); học vấn thấp tăng odds | Thiết kế cắt ngang đô thị | `10.1038/s41371-025-01057-x` |
| 18 | Nambiema A et al. (2025) | Tổng hợp 61 khảo sát (37 nước châu Phi) | 251.761 | Logistic phân cấp ngẫu nhiên | Tuổi cao và BMI cao liên quan hiện mắc; tỷ lệ điều trị và kiểm soát thấp | Tính không đồng nhất giữa các khảo sát | PubMed PMID 41338838 |
| 19 | Lutambi A et al. (2025) | Khảo sát DHS/MIS 2022 (Tanzania) | 13.385 (15–49t) | Logistic & phân tích không gian | Hiện mắc ~11%; khác biệt theo tuổi, vùng địa lý | Nhóm tuổi trẻ hơn (15–49t) | `10.1136/bmjopen-2024-094387` |
| 20 | Asmar I et al. (2025) | Cắt ngang (Palestine) | 1.420 | Chi-square & logistic nhị phân | Tỷ lệ 60% theo ACC/AHA 2017; tuổi, hút thuốc, BMI cao tăng odds | Ngưỡng 130/80 làm tỷ lệ tăng cao | `10.1097/HJH.0000000000004089` |
| 21 | Nasser SM et al. (2025) | Cắt ngang 48 cơ sở (Ả Rập Xê Út) | 14.239 | Logistic đa biến | Tuổi cao, béo phì, đái tháo đường, bệnh tim và cholesterol cao liên quan | Mẫu tại cơ sở chăm sóc ban đầu | `10.1186/s12913-025-12481-7` |
| 22 | Sakboonyarat B et al. (2025) | Cắt ngang đa mức (Thái Lan) | 1.000 bệnh nhân THA | Logistic đa mức | Kiểm soát đạt 63,9% (<140/90); béo phì, thêm muối, ít vận động làm kiểm soát kém | Chỉ gồm bệnh nhân đã điều trị | `10.5334/gh.1515` |
| 23 | Zhang X & Wu J (2025) | Chuỗi khảo sát quốc gia CCDRFS (Trung Quốc) | 120.000 | Logistic đa biến | Hiện mắc tăng 18,9% (2002) → 29,6% (2019); tuổi, BMI, hút thuốc, ít vận động | Cắt ngang lặp lại | `10.1080/08037051.2025.2468172` |
| 24 | NHANES SDOH Study (2025) | Cắt ngang có trọng số (NHANES 2005–2018) | 36.836 | Logistic đa biến có trọng số khảo sát | Bất lợi xã hội tích lũy tăng odds THA theo liều–đáp ứng | Thiết kế cắt ngang | PMC `PMC12592167` |
| 25 | Hoang MV et al. (2026) | WHO STEPS 2021 có trọng số (Việt Nam) | 3.809 | Logistic đa biến có trọng số khảo sát | Hiện mắc có trọng số 26,4%; tích lũy hành vi nguy cơ tăng odds THA | Dữ liệu tự báo cáo hành vi | `10.1186/s13104-026-07909-0` |
| 26 | Hanh HD et al. (2026) | Cắt ngang (Hà Nội, Việt Nam) | 2.912 (18–69t) | Logistic đa biến | Hiện mắc 32,24%; tuổi 45–69, nam giới, đái tháo đường và thừa cân/béo phì tăng odds | Phạm vi một thành phố lớn | `10.52163/yhc.v67i7.5891` |
| 27 | Muammar J et al. (2026) | Cắt ngang chăm sóc ban đầu (Ả Rập Xê Út) | 525 | Logistic đa biến | Tuổi cao, BMI cao và tiền sử bệnh tim mạch liên quan độc lập | Cỡ mẫu phòng khám vừa phải | `10.3390/healthcare14213782` |
| 28 | Liu W et al. (2026) | Cắt ngang quy mô lớn (Anh, Our Future Health) | 1.400.000 | Mô hình liên hệ hiệu chỉnh | Hiện mắc 37,2%, 58,8% chưa phát hiện; tăng theo tuổi, nam, BMI; 50,2% chưa kiểm soát | Tình nguyện viên tham gia nghiên cứu | `10.1136/bmjph-2025-004815` |
| 29 | Utuk OJ et al. (2026) | CCHS 2022 có trọng số (Canada) | 52.735 | Logistic có trọng số + 1.000 bootstrap | Tuổi, thừa cân/béo phì, đái tháo đường tăng odds mạnh | Kết cục tự báo cáo, không đo huyết áp trực tiếp | `10.7759/cureus.117206` |
| 30 | Lagos Screening Study (2026) | Sàng lọc cộng đồng (Nigeria) | 1.547 | Logistic regression | Hiện mắc 52,5%; tuổi, nam giới, BMI cao và học vấn thấp là yếu tố dự báo | Sàng lọc cơ hội, dễ thiên kiến chọn | `10.1186/s12889-026-26310-x` |

**Khoảng trống** (điều y văn chưa trả lời)

1. **Giả định tuyến tính mặc định**: Đa số nghiên cứu hồi quy logistic về tăng huyết áp chỉ đưa tuổi và BMI dưới dạng tuyến tính hoặc chia khoảng thô, ít kiểm định chính thức tính phi tuyến (bậc hai so với trục ghép lập phương tự nhiên RCS) và ít báo cáo tỷ số chênh tương phản có điều kiện theo từng khoảng tuổi/BMI.
2. **Thiếu đánh giá hiệu chuẩn ngoài mẫu bảo toàn cụm**: Nhiều bài báo chỉ báo cáo p-value hoặc OR trong mẫu mà không thẩm định chéo ngoài mẫu theo cấu trúc phân tầng–cụm (Cluster-Safe CV), thiếu điểm Brier và đồ thị hiệu chuẩn 10 phân vị.
3. **Định lượng thiên kiến phương pháp**: Ít nghiên cứu minh họa trực tiếp mức độ sai lệch của OR khi bỏ qua tiêu chí dùng thuốc hạ áp (loại nhầm ca kiểm soát tốt) hoặc khi bỏ trọng số khảo sát trên cùng một bộ dữ liệu tái lập mở.
