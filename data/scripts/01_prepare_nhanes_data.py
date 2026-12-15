#!/usr/bin/env python3
"""Chuẩn bị và kiểm chứng toàn vẹn tệp dữ liệu phân tích NHANES 2017–2018 (n = 3.815).

Nguồn công khai chính thức (CDC/NCHS Public Domain):
  https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?BeginYear=2017
  Các bảng gốc hợp nhất theo SEQN:
    - DEMO_J.XPT (tuổi RIDAGEYR, giới RIAGENDR, thiết kế SDMVSTRA, SDMVPSU, WTMEC2YR)
    - BPX_J.XPT  (huyết áp tâm thu/tâm trương sbp, dbp)
    - BPQ_J.XPT  (thuốc hạ huyết áp kê đơn med)
    - BMX_J.XPT  (chỉ số khối cơ thể BMXBMI)
    - SMQ_J.XPT  (tình trạng hút thuốc former, current)
    - DIQ_J.XPT  (đái tháo đường diabetes)
    - PAQ_J.XPT  (hoạt động thể lực met_week, inactive)

Script kiểm tra:
  1. Nếu có tệp tổng hợp thô trong data/raw/ (không commit lên Git), tái xuất CSV sạch.
  2. Xác minh tệp data/processed/nhanes_2017_2018_hypertension_3815.csv tồn tại,
     đủ 3.815 bản ghi, 19 cột, 15 tầng, 30 cụm và khớp SHA-256.
"""
from __future__ import annotations

import csv
import hashlib
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_XLSX = ROOT / "data" / "raw" / "30_bai_bao_tang_huyet_ap_va_mau_3815.xlsx"
PROCESSED_CSV = ROOT / "data" / "processed" / "nhanes_2017_2018_hypertension_3815.csv"

EXPECTED_COLUMNS = [
    "SEQN", "SDMVSTRA", "SDMVPSU", "WTMEC2YR", "RIDAGEYR", "BMXBMI",
    "sbp", "dbp", "med", "hypertension", "hypertension130", "met_week",
    "age10", "male", "bmi5", "former", "current", "diabetes", "inactive",
]
EXPECTED_ROWS = 3815
EXPECTED_SHA256 = "90cae5411a00231e2530c997c08af7d24825435bd4684e2403b5029aa3da77ee"


def export_from_raw_xlsx(xlsx_path: Path, out_csv: Path) -> None:
    """Trích xuất trang 'Mẫu 3.815' từ tệp Excel thô sang CSV UTF-8 chuẩn."""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rel_ns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    with zipfile.ZipFile(xlsx_path, "r") as z:
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        sst = []
        if "xl/sharedStrings.xml" in z.namelist():
            sst = [
                "".join(t.text or "" for t in si.findall(".//m:t", ns))
                for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns)
            ]
        rels = {
            r.attrib["Id"]: r.attrib["Target"].lstrip("/")
            for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        }
        target_xml = None
        for sheet in wb.findall(".//m:sheets/m:sheet", ns):
            if sheet.attrib.get("name") == "Mẫu 3.815":
                tgt = rels[sheet.attrib[f"{{{rel_ns}}}id"]]
                target_xml = tgt if tgt.startswith("xl/") else f"xl/{tgt}"
                break
        if target_xml is None:
            raise ValueError("Không tìm thấy trang 'Mẫu 3.815' trong tệp Excel thô.")

        rows = []
        for row_el in ET.fromstring(z.read(target_xml)).findall(".//m:sheetData/m:row", ns):
            vals = {}
            for cell in row_el.findall("m:c", ns):
                col = 0
                for ch in "".join(x for x in cell.attrib.get("r", "") if x.isalpha()):
                    col = col * 26 + (ord(ch) - ord("A") + 1)
                ctype = cell.attrib.get("t", "")
                v_el = cell.find("m:v", ns)
                if v_el is not None and v_el.text is not None:
                    val = sst[int(v_el.text)] if ctype == "s" else v_el.text
                else:
                    is_el = cell.find("m:is", ns)
                    val = "".join(x.text or "" for x in is_el.findall(".//m:t", ns)) if is_el is not None else ""
                vals[col - 1] = val
            if vals:
                mx = max(vals)
                rows.append([vals.get(i, "") for i in range(mx + 1)])

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(rows[0])
        for r in rows[1:]:
            if r and r[0]:
                writer.writerow(r)


def verify_processed_csv(csv_path: Path) -> None:
    """Xác minh cấu trúc, tính toàn vẹn thiết kế khảo sát và mã băm SHA-256."""
    if not csv_path.is_file():
        raise FileNotFoundError(
            f"Không tìm thấy {csv_path}. Đặt tệp Excel gốc vào data/raw/ hoặc khôi phục CSV từ repo."
        )
    sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader)
        rows = list(reader)

    assert headers == EXPECTED_COLUMNS, f"Sai cột: {headers}"
    assert len(rows) == EXPECTED_ROWS, f"Sai số dòng: {len(rows)} != {EXPECTED_ROWS}"
    strata = {r[1] for r in rows}
    psus = {(r[1], r[2]) for r in rows}
    assert len(strata) == 15, f"Kỳ vọng 15 tầng, thực tế {len(strata)}"
    assert len(psus) == 30, f"Kỳ vọng 30 cụm sơ cấp, thực tế {len(psus)}"
    assert sha == EXPECTED_SHA256, f"SHA-256 không khớp: {sha}"

    print(
        f"[OK] Đã xác minh {csv_path.relative_to(ROOT).as_posix()}: "
        f"n={len(rows)}, p={len(headers)}, strata={len(strata)}, psus={len(psus)}, sha256={sha[:12]}..."
    )


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    if RAW_XLSX.is_file():
        print(f"Tái tạo CSV sạch từ {RAW_XLSX.name}...")
        export_from_raw_xlsx(RAW_XLSX, PROCESSED_CSV)
    verify_processed_csv(PROCESSED_CSV)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
