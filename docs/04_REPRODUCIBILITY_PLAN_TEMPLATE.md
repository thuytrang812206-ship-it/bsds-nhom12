# 04. Kế hoạch tái lập

| Mục đích | Bảo đảm người khác chạy lại được từ dữ liệu thô |
|---|---|
| Chuẩn đầu ra | CLO6 |
| Hạn | Kế hoạch M2; cập nhật M3 |

## Quản lý

**Quy ước nhánh và commit** (theo CONTRIBUTING hoặc quy ước riêng)

- Nhóm gồm 2 thành viên (`TV1`, `TV2`); tuân thủ hướng dẫn `QUICKSTART.md` và `CONTRIBUTING.md`.
- Thông điệp commit ghi rõ mốc và hạng mục thay đổi theo định dạng `<mốc>: <nội dung ngắn gọn>` (ví dụ: `M2: hoan thien SAP va kiem toan du lieu`, `M3: them notebook phan tich va so tuyen bo`, `M4: hoan thien bao cao cuoi`).
- Mọi thay đổi lớn về thuật toán thống kê hoặc cấu trúc bảng số liệu đều được thành viên còn lại kiểm tra chéo (đặc biệt trên `claims/claim_register.csv` với nguyên tắc `author != reviewer`).

**Môi trường** (phiên bản Python, tệp khoá phiên bản)

- **Ngôn ngữ**: Python `3.12+` (đã kiểm thử cục bộ trên Python `3.14.3` và cấu hình CI tự động trên Python `3.13` qua `.github/workflows/check.yml`).
- **Quản lý gói**: khóa phiên bản chính xác trong `requirements.txt` (`pandas==2.3.3`, `numpy==2.5.5`, `scipy==1.18.1`, `statsmodels==0.15.0`, `matplotlib==3.11.2`, `pyyaml==6.0.4`, `nbformat==5.11.1`, `nbclient==0.11.0`, `ipykernel==7.4.0`, `pytest==9.2.0`).
- **Tự chủ thuật toán**: thư viện lõi `src/survey_stats.py` viết bằng Python chuẩn để bảo đảm kết quả hồi quy logistic có trọng số IRLS và phương sai Sandwich–Taylor không bị trôi số học giữa các phiên bản thư viện bên thứ ba.

**Từ điển dữ liệu** (vị trí và người cập nhật; xem data/data_dictionary.csv)

- Vị trí: `data/data_dictionary.csv` (mô tả đủ 19 biến của `data/processed/nhanes_2017_2018_hypertension_3815.csv` với kiểu dữ liệu, đơn vị đo và khoảng giá trị hợp lệ thực đo).
- Người phụ trách cập nhật: `TV1` biên soạn, `TV2` đối chiếu 100% tên cột với tệp CSV và kiểm tra tự động bằng `python run.py check`.

## Thực thi

**Trình tự chạy** (lệnh và notebook theo thứ tự)

Toàn bộ đường dẫn dùng đường dẫn tương đối thông qua `src/paths.py` (`ROOT`, `FIGURES`, `REPORT`), tuyệt đối không dùng đường dẫn cứng trên máy cá nhân:
1. `python run.py setup` — khởi tạo `.venv` và cài đúng phiên bản trong `requirements.txt`.
2. `python run.py data` — thực thi `data/scripts/01_prepare_nhanes_data.py` để kiểm chứng (hoặc tái xuất từ `data/raw/`) tệp `data/processed/nhanes_2017_2018_hypertension_3815.csv` khớp `SHA-256`.
3. `python run.py analysis` — chạy tuần tự 3 notebook từ kernel sạch:
   - `notebooks/01_cleaning.ipynb` → xuất `reports/audit_summary.json`
   - `notebooks/02_eda.ipynb` → xuất `reports/table_eda_subgroups.csv` và `reports/figures/fig1_prevalence_subgroups.png`
   - `notebooks/03_inference.ipynb` → xuất `reports/table_regression_contrasts.csv`, `reports/model_results_summary.json`, `reports/figures/fig2_calibration_m3.png`, `reports/figures/fig3_nonlinear_curves.png`
4. `python run.py check M4` — kiểm tra cấu trúc, README, từ điển, sổ tuyên bố, DOI trực tuyến, dữ liệu nhạy cảm và chạy lại notebook trên thư mục tạm sạch.

**Hạt giống ngẫu nhiên** (mặc định 42)

Cố định `SEED = 42` ở đầu cả 3 notebook (`random.seed(42)` và `random.Random(42)` cho 100 lượt tái lấy mẫu cụm theo tầng — Cluster Bootstrap). Phân chia 5 phần thẩm định chéo theo tầng (`fold = stratum_index % 5`) hoàn toàn tất định.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

- **Kiểm chứng cục bộ (`TV2`, ngày 15/12/2026, Windows / Python 3.14.3)**: Chạy toàn bộ `data/scripts/01_prepare_nhanes_data.py` và các khối tính toán của `01_cleaning.ipynb`, `02_eda.ipynb`, `03_inference.ipynb` từ thư mục `notebooks/`. Toàn bộ khẳng định (`assert`) đạt 100%; sai lệch tối đa giữa 9 tỷ số chênh tính bởi `src/survey_stats.py` và bảng tham chiếu R `survey` (`data/reference_regression_contrasts.csv`) bằng **`0,000000`**.
- **Kiểm chứng tự động trên môi trường sạch CI (GitHub Actions `ubuntu-latest`, Python 3.13)**: Cấu hình trong `.github/workflows/check.yml` tự động cài `requirements.txt`, chạy `python run.py test` và thực thi toàn bộ 3 notebook (bao gồm xuất hình PNG bằng `matplotlib`) từ kernel sạch mỗi lần push lên `main`.
