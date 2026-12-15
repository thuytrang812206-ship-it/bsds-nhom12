# Bắt đầu nhanh

Làm lần lượt từ bước 1. Kết thúc, nhóm có repo riêng và biết phải nộp gì cho mốc M1.
Gặp lỗi: xem [docs/FAQ.md](docs/FAQ.md). Xem bài làm mẫu: [dự án ví dụ](https://github.com/fossbk-spec/bsds-project-template/tree/example).

## Bước 1. Tạo repo nhóm (một người làm)

1. Mở https://github.com/fossbk-spec/bsds-project-template
2. Bấm **Use this template** → **Create a new repository**.
3. Đặt tên **đúng mẫu** `bsds-<mã lớp>-nhom<hai chữ số>`, ví dụ lớp 123456, nhóm 3: `bsds-123456-nhom03`. Chọn **Private**, bấm **Create**.
4. Vào **Settings** → **Collaborators** → **Add people**: mời bạn cùng nhóm và giảng viên (`fossbk-spec`).
5. Gửi đường dẫn repo cho giảng viên qua kênh của lớp. Nếu sau vài ngày lời mời hết hạn mà chưa được nhận, mời lại.

> Phần chữ và mã của bài (không gồm tệp dữ liệu) có thể được gửi tới dịch vụ AI (Claude, Codex) để hỗ trợ giảng viên review. AI không chấm điểm. Nếu không đồng ý, báo giảng viên để được review thủ công.

> Không đưa lên GitHub: dữ liệu bệnh nhân, họ tên và mã số sinh viên, dữ liệu có thoả thuận truy cập, mật khẩu hoặc khoá.

## Bước 2. Chọn cách làm việc (mỗi người)

### Cách A: GitHub Codespaces, không cần cài gì
Trong repo nhóm: **Code** → **Codespaces** → **Create codespace on main**. Chờ cài đặt xong rồi sang bước 3.
Codespaces có hạn mức miễn phí; xem mức còn lại trong phần cài đặt tài khoản GitHub.

### Cách B: Máy cá nhân
1. Cài [Python 3.12 trở lên](https://www.python.org/downloads/) (Windows: đánh dấu **Add python.exe to PATH**) và [Git](https://git-scm.com/downloads).
2. Mở Terminal (macOS, Linux) hoặc PowerShell (Windows):

```bash
git clone https://github.com/<tai-khoan>/<ten-repo>.git
cd <ten-repo>
python run.py setup
```

Trên macOS và Linux, nếu không có lệnh `python`, dùng `python3`.

## Bước 3. Chạy kiểm tra lần đầu

```bash
python run.py check
```

Bạn sẽ thấy vài dòng `[LỖI]`. **Đó là bình thường**: các ô chưa được điền. Mỗi lỗi có dòng `Cách sửa`.

## Bước 4. Làm mốc M1

Làm theo [docs/milestones/M1.md](docs/milestones/M1.md).

## Bước 5. Lưu và nộp bài

**Cách nộp:** đến hạn, giảng viên lấy phiên bản đang có trên nhánh `main`. Không cần tạo tag hay gửi tệp.

**Nhóm 1–2 người** được lưu thẳng vào `main`:

- Trên trình duyệt: mở tệp → biểu tượng bút chì → sửa → **Commit changes** → **Commit directly to the main branch**.
- Bằng dòng lệnh:

```bash
git pull
git status                       # xem tệp đã đổi
git add docs project.yml prompts reports
git commit -m "M1: ban y tuong"
git push
```

**Nhóm từ 3 người** dùng nhánh và Pull Request, có một thành viên khác review rồi **Merge** trước hạn: xem [CONTRIBUTING.md](CONTRIBUTING.md). Bài còn nằm ở nhánh khác không được tính là đã nộp.

## Bước 6 (một người, khi đã cài GitHub CLI). Tạo danh sách việc

```bash
gh auth login
python run.py github --dry-run   # xem trước
python run.py github             # tạo milestone và issue
```

## Sau M1

[M2](docs/milestones/M2.md) · [M3](docs/milestones/M3.md) · [M4](docs/milestones/M4.md)
