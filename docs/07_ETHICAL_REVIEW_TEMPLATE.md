# 07. Đánh giá đạo đức

| Mục đích | Sàng lọc sớm quyền dùng dữ liệu, rồi đánh giá đầy đủ |
|---|---|
| Chuẩn đầu ra | CLO7 |
| Hạn | Phần A: M2; phần B: M4 |

## Phần A. Sàng lọc

**Có dữ liệu về người không** (loại dữ liệu)

Có — dữ liệu thứ cấp cấp độ cá thể về nhân khẩu học, chỉ số nhân trắc (BMI), huyết áp, tình trạng dùng thuốc và hành vi sức khỏe từ khảo sát quần thể người trưởng thành (CDC/NCHS NHANES 2017–2018, `n = 3.815`). Không bao gồm hình ảnh y khoa, mẫu sinh học, dữ liệu di truyền hay hồ sơ bệnh án điện tử thô.

**Quyền sử dụng và chấp thuận** (giấy phép, hội đồng đạo đức, chấp thuận tham gia)

Khảo sát NHANES 2017–2018 được phê duyệt bởi Hội đồng Đạo đức Nghiên cứu của Trung tâm Thống kê Y tế Quốc gia Hoa Kỳ (**NCHS Research Ethics Review Board — ERB**, giao thức #2011-17 và #2018-01), tất cả người tham gia đã ký văn bản đồng thuận (informed consent) trước khi phỏng vấn và khám sức khỏe. Bộ tệp sử dụng công khai thuộc **U.S. Government Public Domain**, miễn yêu cầu phê duyệt IRB riêng cho phân tích thứ cấp dữ liệu đã ẩn danh công khai.

**Nguy cơ định danh** (biến có thể tái định danh và cách xử lý)

Bộ dữ liệu công khai đã được NCHS loại bỏ mọi thông tin định danh trực tiếp (họ tên, ngày sinh, địa chỉ, số an sinh xã hội) và không chứa mã địa lý cấp hạt/tiểu bang. Chỉ giữ mã `SEQN` nội bộ khảo sát và tuổi nguyên trong khoảng 20–69. Tổ hợp 19 biến phân tích không cho phép tái định danh cá nhân; nhóm cam kết không tìm cách liên kết ngược với bất kỳ nguồn dữ liệu định danh nào khác.

## Phần B. Đánh giá đầy đủ

**Riêng tư và bảo mật** (biện pháp đã thực hiện theo quy định áp dụng)

- Tuân thủ nguyên tắc loại bỏ định danh cá nhân (HIPAA Safe Harbor / nguyên tắc bảo vệ dữ liệu y tế): kho lưu trữ chỉ chứa tệp CSV đã ẩn danh công khai của CDC/NCHS, không có dữ liệu thô chưa kiểm soát trong `data/raw/`.
- Toàn bộ mã nguồn, tài liệu và slide trình bày trên kho công khai đã loại bỏ họ tên sinh viên, mã số sinh viên, email cá nhân, số điện thoại và khóa API (xác minh bằng bộ quét tự động `scripts/check_project.py` mục 6).

**Công bằng và sai lệch** (kết quả theo phân nhóm, giới hạn cỡ mẫu phân nhóm)

Nhóm đã kiểm tra trực tiếp hiệu năng và độ bền của ước lượng trên các phân nhóm nhân khẩu nhạy cảm trong phân tích độ nhạy (Tuần 11 / `notebooks/03_inference.ipynb`):
- **Theo giới tính**: Ở cả nữ (`n = 1.969`) và nam (`n = 1.846`), tuổi, BMI và đái tháo đường đều giữ mối liên quan cùng chiều rõ rệt; tuy nhiên tốc độ tăng odds theo tuổi từ 35 → 45 ở nữ cao hơn nam (`OR = 3,92` vs `2,19`, phù hợp tương tác `Tuổi × Giới`, $p = 0{,}0011$), phản ánh sự thay đổi sinh lý–nội tiết tiền mãn kinh/mãn kinh. Nếu dùng một mô hình không chú ý tới đặc trưng theo giới có thể đánh giá thấp mức gia tăng nguy cơ theo tuổi ở phụ nữ trung niên.
- **Theo nhóm tuổi**: Ở nhóm trẻ 20–44 tuổi (`n = 1.722`), giới nam (`OR = 2,66`) và BMI (`OR = 1,48`) nổi bật trong khi số ca đái tháo đường rất ít nên ước lượng cho đái tháo đường ở nhóm trẻ có độ bất định lớn (`OR = 0,86`); ngược lại ở nhóm 45–69 tuổi (`n = 2.093`), đái tháo đường là yếu tố rất mạnh (`OR = 2,97`).
- **Giới hạn đại diện chủng tộc & địa lý**: Mô hình hiện tại không đưa biến chủng tộc/kinh tế–xã hội vào hệ số để giữ tính diễn giải lâm sàng gọn nhẹ và do dữ liệu lấy từ Hoa Kỳ; không được mặc định mô hình hoạt động đồng đều cho mọi nhóm sắc tộc hay quần thể Việt Nam mà chưa hiệu chuẩn ngoại lai (external validation).

**An toàn khi triển khai** (vai trò hỗ trợ, giám sát của người chuyên môn)

- Mô hình chỉ đóng vai trò **công cụ phân tầng nguy cơ sàng lọc ban đầu** (Clinical Decision Support — CDSS ở mức gợi ý ưu tiên đo huyết áp), **tuyệt đối không thay thế bác sĩ hay thiết bị đo huyết áp** để chẩn đoán hoặc kê đơn thuốc.
- Bất kỳ ứng dụng thực tế nào phải duy trì cơ chế **Human-in-the-loop** (bác sĩ/điều dưỡng xác nhận lại bằng huyết áp đo đúng chuẩn lặp lại) và công bố rõ xác suất dương tính giả (~50% ở ngưỡng 28,3%) cũng như âm tính giả (~24%) để tránh gây lo âu không cần thiết hoặc chủ quan bỏ sót bệnh.
