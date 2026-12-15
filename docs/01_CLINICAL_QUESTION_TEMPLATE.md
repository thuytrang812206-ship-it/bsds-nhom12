# 01. Câu hỏi lâm sàng

| Mục đích | Chuyển vấn đề y sinh thành câu hỏi trả lời được |
|---|---|
| Chuẩn đầu ra | CLO1 |
| Hạn | Ý tưởng M1 (tuần 4); hoàn thiện M2 (tuần 8) |

## Bối cảnh

**Bối cảnh** (thực trạng y tế hoặc kỹ thuật và khoảng trống tri thức)

Tăng huyết áp là yếu tố nguy cơ hàng đầu gây đột quỵ, nhồi máu cơ tim, suy tim và bệnh thận mạn trên toàn cầu cũng như tại Việt Nam. Trong nhiều phân tích dịch tễ học phổ biến trên dữ liệu khảo sát quốc gia, hai sai sót phương pháp thường gặp làm sai lệch ước lượng lâm sàng: (1) bỏ qua thiết kế lấy mẫu phức hợp nhiều giai đoạn (trọng số khám, phân tầng và cụm sơ cấp), dẫn đến sai lệch hệ số và thu hẹp giả tạo khoảng tin cậy; (2) giả định mối liên hệ tuyến tính đơn giản của tuổi và chỉ số khối cơ thể (BMI) trên thang logit hoặc bỏ qua nhóm người bệnh đang kiểm soát huyết áp tốt nhờ thuốc hạ áp kê đơn. Cần một phân tích tái lập, có kiểm định dạng hàm phi tuyến, kiểm chứng chéo theo cụm và kiểm tra độ nhạy đa chiều trên bộ dữ liệu công khai chuẩn hóa (CDC/NCHS NHANES 2017–2018) để cung cấp bằng chứng định lượng tin cậy phục vụ sàng lọc nguy cơ.

**Các bên liên quan** (ai hưởng lợi hoặc chịu tác động)

- **Bác sĩ chăm sóc ban đầu và nhân viên y tế cộng đồng**: sử dụng các yếu tố nguy cơ dễ thu thập (tuổi, giới, BMI, đái tháo đường, hành vi) để ưu tiên đối tượng cần đo huyết áp sàng lọc và quản lý bệnh đồng mắc.
- **Nhà hoạch định chính sách y tế công cộng và nghiên cứu viên dịch tễ học**: hiểu rõ ảnh hưởng của định nghĩa ngưỡng chẩn đoán (140/90 so với 130/80 mmHg), tiêu chí dùng thuốc và trọng số khảo sát đến ước lượng gánh nặng bệnh tật.
- **Người trưởng thành 20–69 tuổi**: đối tượng hưởng lợi gián tiếp từ chiến lược truyền thông phòng ngừa thừa cân/béo phì và kiểm soát bệnh chuyển hóa đi kèm.

## Câu hỏi

**Quần thể** (đối tượng và tiêu chí chọn, loại)

- **Tiêu chí chọn**: Người trưởng thành từ 20 đến 69 tuổi tham gia khám tại trung tâm khám di động (MEC) trong Khảo sát Dinh dưỡng và Sức khỏe Quốc gia Hoa Kỳ (CDC/NCHS NHANES chu kỳ 2017–2018), có đủ số đo huyết áp hợp lệ, chỉ số khối cơ thể (`BMXBMI`), trọng số khám dương (`WTMEC2YR > 0`) và thông tin đầy đủ các biến giải thích chính (`n = 3.815`).
- **Tiêu chí loại**: Người dưới 20 tuổi hoặc từ 70 tuổi trở lên; các bản ghi thiếu trọng số MEC, thiếu số đo huyết áp hoặc thiếu giá trị ở các biến giải thích thiết yếu trong mô hình đa biến.

**Can thiệp hoặc phơi nhiễm** (PICO hoặc PECO; phép đo mới nếu là nghiên cứu đo lường)

Thiết kế quan sát cắt ngang theo khung **PECO** với 6 nhóm phơi nhiễm lâm sàng–hành vi:
1. Tuổi (`RIDAGEYR`, chuẩn hóa `age10 = (RIDAGEYR − 45)/10`, bước 10 năm, xét thêm `age10²`).
2. Chỉ số khối cơ thể (`BMXBMI`, chuẩn hóa `bmi5 = (BMXBMI − 25)/5`, bước 5 kg/m², xét thêm `bmi5²`).
3. Giới tính sinh học (`male`: nam so với nữ).
4. Tình trạng hút thuốc lá (`former`: đã bỏ; `current`: đang hút).
5. Tiền sử được nhân viên y tế chẩn đoán đái tháo đường (`diabetes`).
6. Mức độ hoạt động thể lực theo khuyến cáo WHO (`inactive`: `< 600` MET-phút/tuần).

**So sánh** (nhóm hoặc phương pháp tham chiếu)

- Nhóm tham chiếu cho các biến phân loại: nữ giới (`male = 0`), chưa từng hút thuốc lá (`former = 0, current = 0`), không mắc đái tháo đường hoặc mức giáp ranh (`diabetes = 0`), đủ hoạt động thể lực (`met_week ≥ 600` MET-phút/tuần, `inactive = 0`).
- So sánh tương phản có điều kiện cho biến liên tục phi tuyến: tuổi `35 → 45` và `55 → 65` tuổi; BMI `25 → 30` và `30 → 35` kg/m².

**Kết cục** (biến đo, đơn vị, thời điểm)

- **Kết cục chính (`hypertension`, nhị phân 0/1)**: Có tăng huyết áp tại thời điểm khám MEC nếu huyết áp tâm thu trung bình `sbp ≥ 140` mmHg, hoặc huyết áp tâm trương trung bình `dbp ≥ 90` mmHg, hoặc hiện đang sử dụng thuốc hạ huyết áp kê đơn (`med = 1`).
- **Kết cục độ nhạy (`hypertension130`, nhị phân 0/1)**: Theo ngưỡng ACC/AHA 2017 (`sbp ≥ 130` mmHg hoặc `dbp ≥ 80` mmHg hoặc `med = 1`).

**Câu hỏi nghiên cứu** (một câu hỏi chính)

Ở người trưởng thành Hoa Kỳ từ 20 đến 69 tuổi trong khảo sát NHANES 2017–2018, các yếu tố tuổi, chỉ số khối cơ thể, giới tính, tình trạng hút thuốc, đái tháo đường và ít hoạt động thể lực có mối liên quan độc lập (tính theo tỷ số chênh hiệu chỉnh có trọng số khảo sát và dạng hàm phi tuyến) với tình trạng hiện mắc tăng huyết áp (ngưỡng ≥ 140/90 mmHg hoặc đang dùng thuốc hạ áp) như thế nào, và mô hình hồi quy logistic đa biến đạt mức phân định–hiệu chuẩn ngoài mẫu ra sao?

## Giả thuyết và tác động

**Giả thuyết H0 và Ha** (nếu câu hỏi là ước lượng, nêu đại lượng cần ước lượng và ngưỡng chấp nhận)

- **Giả thuyết chính (liên quan độc lập)**:
  - $H_{0j}: \beta_j = 0$ (tương đương $\text{OR}_j = 1$) — yếu tố $j$ không có mối liên quan độc lập với tình trạng hiện mắc tăng huyết áp sau khi hiệu chỉnh các yếu tố còn lại và thiết kế khảo sát phức hợp.
  - $H_{aj}: \beta_j \neq 0$ (tương đương $\text{OR}_j \neq 1$) ở mức ý nghĩa hai phía $\alpha = 0{,}05$ với bậc tự do khảo sát $d = 15$.
- **Giả thuyết dạng hàm phi tuyến**:
  - $H_{0,\text{quad}}: \beta_{\text{age10}^2} = \beta_{\text{bmi5}^2} = 0$ (liên hệ trên thang logit là tuyến tính).
  - $H_{a,\text{quad}}$: Ít nhất một hệ số bậc hai khác 0 (kiểm định Wald đồng thời hiệu chỉnh $F(2, 14)$ ở $\alpha = 0{,}05$).
- **Mục tiêu dự đoán ngoài mẫu**: Đánh giá diện tích dưới đường cong ROC-AUC có trọng số (kỳ vọng $\ge 0{,}75$), điểm Brier và độ dốc hiệu chuẩn gần $1{,}0$ qua thẩm định chéo 5 phần theo tầng khảo sát.

**Tác động kỳ vọng** (kết quả giúp cải thiện điều gì, trong giới hạn nào)

Kết quả giúp định lượng chính xác các yếu tố nguy cơ cốt lõi có thể thu thập nhanh ở tuyến chăm sóc ban đầu, chứng minh vai trò then chốt của việc giữ tiêu chí đang dùng thuốc hạ áp và áp dụng đúng trọng số khảo sát, đồng thời cung cấp một quy trình mã nguồn mở có thể tái lập 100% làm chuẩn tham chiếu giáo dục. Trong giới hạn nghiên cứu cắt ngang, kết quả dùng để hỗ trợ phân tầng sàng lọc và nhận diện nhóm nguy cơ cao, không dùng để suy diễn nhân quả hoặc thay thế phép đo huyết áp trực tiếp để chẩn đoán lâm sàng.
