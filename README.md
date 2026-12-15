# Phân tích các yếu tố nguy cơ liên quan đến tăng huyết áp bằng hồi quy logistic nhị phân (NHANES 2017–2018)

Dự án học phần **Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (BSDS)** — Nhóm 12 (`TV1`, `TV2`).

## 1. Mục tiêu dự án
Đánh giá gánh nặng hiện mắc và định lượng mối liên quan độc lập (cùng dạng hàm phi tuyến) của 6 nhóm yếu tố nguy cơ lâm sàng–hành vi (tuổi, chỉ số khối cơ thể BMI, giới tính, tình trạng hút thuốc lá, đái tháo đường đã chẩn đoán và mức độ hoạt động thể lực) với tình trạng tăng huyết áp ở người trưởng thành 20–69 tuổi, tôn trọng hoàn toàn thiết kế khảo sát phức hợp nhiều giai đoạn (trọng số, phân tầng và cụm sơ cấp), đồng thời đánh giá khả năng phân định, hiệu chuẩn ngoài mẫu và độ vững của kết luận qua 6 kịch bản độ nhạy.

## 2. Mô tả dữ liệu
- **Nguồn gốc**: Khảo sát Dinh dưỡng và Sức khỏe Quốc gia Hoa Kỳ **CDC/NCHS NHANES chu kỳ 2017–2018** (hợp nhất từ 7 tệp công khai `DEMO_J`, `BPX_J`, `BPQ_J`, `BMX_J`, `SMQ_J`, `DIQ_J`, `PAQ_J` theo mã `SEQN`).
- **Cỡ mẫu & thiết kế**: `n = 3.815` người trưởng thành (20–69 tuổi), 19 biến (`data/processed/nhanes_2017_2018_hypertension_3815.csv`), gồm 15 tầng khảo sát (`SDMVSTRA`), 30 cụm sơ cấp (`SDMVPSU`, bậc tự do `d = 15`), tổng trọng số khám `WTMEC2YR = 185.320.941`. Trong mẫu có `1.319` ca tăng huyết áp theo ngưỡng chính 140/90 mmHg hoặc đang dùng thuốc hạ áp (tỷ lệ có trọng số `28,27%`, KTC 95%: `25,00%–31,78%`; bao gồm `580` ca đang kiểm soát huyết áp dưới 140/90 bằng thuốc) và `1.928` ca theo ngưỡng 130/80 mmHg (`44,60%`, KTC 95%: `41,59%–47,64%`).
- **Giấy phép & quyền chia sẻ**: Dữ liệu sử dụng công khai của Chính phủ Hoa Kỳ (**Public Domain / tương đương CC0 1.0**), đã loại bỏ mọi thông tin định danh cá nhân (PII/PHI), được phép phân phối lại (`redistributable: true`, khai báo tại `data/manifest.yml` và `data/data_dictionary.csv`).
- **Cơ sở đối chiếu y văn**: 30 bài báo khoa học giai đoạn 2022–2026 (`data/literature_30_papers.csv`, tổng hợp chi tiết trong `docs/03_LITERATURE_REVIEW_TEMPLATE.md`).

## 3. Quy trình làm việc
```text
CDC/NCHS NHANES 2017–2018 (7 bảng XPT)
  └── data/scripts/01_prepare_nhanes_data.py  (kiểm chứng toàn vẹn & SHA-256)
        └── data/processed/nhanes_2017_2018_hypertension_3815.csv
              ├── notebooks/01_cleaning.ipynb   (kiểm toán 19 biến, khuyết, cấu thành kết cục)
              ├── notebooks/02_eda.ipynb        (tỷ lệ có trọng số Taylor, đơn biến, VIF, hình 1)
              └── notebooks/03_inference.ipynb  (4 mô hình lồng nhau, RCS, Cook/LOSO, CV 5 phần, 6 kịch bản độ nhạy, hình 2–3)
                    └── reports/ (final_report.md, bảng kết quả CSV/JSON, figures/, slides/)
```

Các mô-đun cốt lõi được đóng gói tại `src/survey_stats.py` (cài đặt hồi quy logistic có trọng số IRLS và ma trận hiệp phương sai Sandwich–Taylor bằng Python chuẩn, kiểm chứng khớp tuyệt đối sai lệch `0,000000` trên cả 9 tương phản với bảng tham chiếu R `survey` trong `data/reference_regression_contrasts.csv`). Mọi đường dẫn ghi hình và bảng kết quả đều đi qua `src/paths.py`.

## 4. Cài đặt và thực thi
Yêu cầu **Python 3.12 trở lên** và **Git** (hoặc GitHub Codespaces). Chạy được trên Windows, macOS, Linux:

```bash
python run.py setup       # tạo môi trường ảo .venv và cài requirements.txt
python run.py data        # kiểm chứng toàn vẹn tệp CSV sạch (SHA-256, 15 tầng, 30 cụm)
python run.py analysis    # chạy tuần tự 01_cleaning -> 02_eda -> 03_inference (SEED = 42)
python run.py check M4    # kiểm tra tự động toàn bộ tiêu chí dự án
python run.py report      # sinh báo cáo trạng thái dự án
```

> **Lưu ý về mục khai báo AI**: Hai tệp `docs/AI_USAGE_DECLARATION.md` và `prompts/PROMPT_LOG.md` được khởi tạo sẵn theo đúng cấu trúc mẫu để nhóm cập nhật nhật ký trao đổi AI sau.

## 5. Giới hạn của nghiên cứu
- **Thiết kế cắt ngang**: Tỷ số chênh (OR) phản ánh mối liên quan với tình trạng hiện mắc, không chứng minh quan hệ nhân quả và không tương đương nguy cơ mới mắc (incidence) theo thời gian; dễ xuất hiện ngược chiều nhân quả với hành vi lối sống (như đã bỏ hút thuốc sau khi được chẩn đoán).
- **Khả năng suy rộng địa lý**: Tỷ lệ hiện mắc nền `28,27%` đại diện cho dân số trưởng thành 20–69 tuổi Hoa Kỳ (2017–2018), không suy rộng trực tiếp sang Việt Nam do khác biệt nhân khẩu học và hệ thống y tế (dù chiều hướng 4 yếu tố nguy cơ cốt lõi tương đồng với khảo sát STEPS Việt Nam 2021 và Hà Nội 2025).
- **Sai số đo và biến chưa quan sát**: Huyết áp đo trong một buổi khám duy nhất tại MEC (không thay thế chẩn đoán lâm sàng nhiều lần thăm khám); đái tháo đường, hút thuốc và hoạt động thể lực là dữ liệu tự báo cáo; thiếu các biến quan trọng như lượng muối ăn hàng ngày, tiền sử gia đình và chức năng thận.
- **Bậc tự do thiết kế**: Với 15 tầng và 30 cụm (`d = 15`), số bậc tự do hữu hạn giới hạn việc mở rộng quá nhiều số hạng tương tác đồng thời.

---

## Lộ trình và tiến độ các mốc (M1 – M4)

| Mốc | Tuần | Biểu mẫu và sản phẩm | Trạng thái |
|---|---|---|---|
| **M1** | 4 | `project.yml`, `docs/01` (ý tưởng), `reports/progress/M1.md` | Đã hoàn thiện |
| **M2** | 8 | `docs/01`, `02`, `03` (30 bài báo & 23 DOI xác minh), `04`, `05` (SAP), `07` phần A, `data/manifest.yml`, `README.md` mục 1–2, `reports/progress/M2.md` | Đã hoàn thiện |
| **M3** | 12 | `data/processed/*.csv`, `data/data_dictionary.csv`, `notebooks/01–03`, `claims/claim_register.csv`, cập nhật `04`–`05`, `06`, `reports/progress/M3.md` | Đã hoàn thiện |
| **M4** | 15 | `docs/06`, `07` phần B, `08`, `docs/CONTRIBUTIONS.md`, `reports/final_report.md`, `reports/slides/`, `releases/v1.0.0.md`, `reports/progress/M4.md` | Đã hoàn thiện *(chờ bổ sung mục AI tại `docs/AI_USAGE_DECLARATION.md` & `prompts/PROMPT_LOG.md`)* |

## Tài liệu và báo cáo chính
- Biểu mẫu thiết kế 01–08: thư mục `docs/`
- Sổ đăng ký tuyên bố khoa học: `claims/claim_register.csv`
- Báo cáo tổng kết cuối kỳ: `reports/final_report.md`
- Báo cáo tiến độ các mốc M1–M4: `reports/progress/`
- Slide trình bày đã ẩn danh: `reports/slides/`

## Giấy phép
Mã nguồn: MIT (`LICENSE`). Tài liệu và biểu mẫu: CC BY 4.0 (`LICENSE-docs`). Dữ liệu NHANES 2017–2018: U.S. Government Public Domain.
