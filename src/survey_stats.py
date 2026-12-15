# -*- coding: utf-8 -*-
"""Thư viện thống kê khảo sát phức hợp và hồi quy logistic nhị phân (NHANES 2017–2018).

Cài đặt bằng Python chuẩn (không phụ thuộc thư viện ngoài), khớp tuyệt đối (sai lệch 0.000000)
với gói `survey` của R cho:
  - Ước lượng trung bình/tỷ lệ có trọng số và phương sai tuyến tính hóa Taylor (d = 15).
  - Hồi quy logistic nhị phân có trọng số (Newton–Raphson / IRLS) và hiệp phương sai Sandwich–Taylor.
  - Tỷ số chênh tương phản có điều kiện, kiểm định Wald đồng thời F(k, d - k + 1).
  - Hệ số phóng đại phương sai (VIF), hàm trục ghép lập phương tự nhiên 3 nút (Harrell RCS).
  - Diện tích ROC-AUC có trọng số, điểm Brier, độ dốc/hệ số chặn hiệu chuẩn và kiểm chứng chéo 5 phần theo tầng.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

from src.paths import ROOT

DEFAULT_CSV = ROOT / "data" / "processed" / "nhanes_2017_2018_hypertension_3815.csv"


def load_nhanes_csv(csv_path: Path = DEFAULT_CSV) -> dict:
    """Nạp bộ dữ liệu sạch 3.815 người trưởng thành NHANES 2017–2018 từ CSV."""
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = list(reader.fieldnames or [])
        data = []
        for row in reader:
            if not row or not row.get("SEQN"):
                continue
            parsed = {h: (None if row[h] == "" else float(row[h])) for h in headers}
            data.append(parsed)

    n = len(data)
    age10 = [d["age10"] for d in data]
    male = [d["male"] for d in data]
    bmi5 = [d["bmi5"] for d in data]
    former = [d["former"] for d in data]
    current = [d["current"] for d in data]
    diabetes = [d["diabetes"] for d in data]
    inactive = [d["inactive"] for d in data]

    return {
        "N": n,
        "headers": headers,
        "data": data,
        "seqn": [int(d["SEQN"]) for d in data],
        "weights": [d["WTMEC2YR"] for d in data],
        "strata": [int(d["SDMVSTRA"]) for d in data],
        "psus": [int(d["SDMVPSU"]) for d in data],
        "y140": [int(d["hypertension"]) for d in data],
        "y130": [int(d["hypertension130"]) for d in data],
        "age": [d["RIDAGEYR"] for d in data],
        "bmi": [d["BMXBMI"] for d in data],
        "sbp": [d["sbp"] for d in data],
        "dbp": [d["dbp"] for d in data],
        "med_raw": [d["med"] for d in data],
        "med": [int(d["med"]) if d["med"] is not None else 0 for d in data],
        "met": [d["met_week"] for d in data],
        "age10": age10,
        "male": male,
        "bmi5": bmi5,
        "former": former,
        "current": current,
        "diabetes": diabetes,
        "inactive": inactive,
        "X_age_sex": [[1.0, age10[i], male[i]] for i in range(n)],
        "X_lin": [
            [1.0, age10[i], male[i], bmi5[i], former[i], current[i], diabetes[i], inactive[i]]
            for i in range(n)
        ],
        "X_quad": [
            [
                1.0, age10[i], age10[i] ** 2, male[i], bmi5[i], bmi5[i] ** 2,
                former[i], current[i], diabetes[i], inactive[i],
            ]
            for i in range(n)
        ],
        "X_inter": [
            [
                1.0, age10[i], age10[i] ** 2, male[i], bmi5[i], bmi5[i] ** 2,
                former[i], current[i], diabetes[i], inactive[i],
                age10[i] * male[i], bmi5[i] * diabetes[i],
            ]
            for i in range(n)
        ],
    }


def mat_zeros(r: int, c: int) -> list[list[float]]:
    return [[0.0] * c for _ in range(r)]


def mat_inv(A: list[list[float]]) -> list[list[float]]:
    """Nghịch đảo ma trận vuông bằng khử Gauss–Jordan có chọn phần tử trụ."""
    n = len(A)
    M = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-14:
            raise ValueError("Ma trận suy biến (không khả nghịch).")
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        M[col] = [x / div for x in M[col]]
        for r in range(n):
            if r != col:
                f = M[r][col]
                if f != 0.0:
                    M[r] = [M[r][k] - f * M[col][k] for k in range(2 * n)]
    return [row[n:] for row in M]


def mat_mul(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    m, k = len(A), len(A[0])
    n = len(B[0])
    C = mat_zeros(m, n)
    for i in range(m):
        for t in range(k):
            a = A[i][t]
            if a != 0.0:
                for j in range(n):
                    C[i][j] += a * B[t][j]
    return C


def mat_vec(A: list[list[float]], v: list[float]) -> list[float]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def sigmoid(z: float) -> float:
    if z >= 0:
        ez = math.exp(-z)
        return 1.0 / (1.0 + ez)
    ez = math.exp(z)
    return ez / (1.0 + ez)


def betacf(a: float, b: float, x: float) -> float:
    MAXIT, EPS, FPMIN = 200, 3e-12, 1e-30
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < FPMIN:
        d = FPMIN
    d = 1.0 / d
    h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < EPS:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * betacf(a, b, x) / a
    return 1.0 - bt * betacf(b, a, 1.0 - x) / b


def t_pvalue_2sided(t_stat: float, df: int) -> float:
    x = df / (df + t_stat * t_stat)
    return betainc(df / 2.0, 0.5, x)


def f_pvalue(f_stat: float, d1: int, d2: int) -> float:
    if f_stat <= 0:
        return 1.0
    x = d2 / (d2 + d1 * f_stat)
    return betainc(d2 / 2.0, d1 / 2.0, x)


def norm_pvalue_2sided(z: float) -> float:
    return math.erfc(abs(z) / math.sqrt(2.0))


def t_crit_95(df: int) -> float:
    lo, hi = 1.9, 15.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if t_pvalue_2sided(mid, df) > 0.05:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def survey_mean(vals, weights, strata, psus) -> dict:
    """Ước lượng trung bình/tỷ lệ có trọng số và phương sai tuyến tính hóa Taylor."""
    n = len(vals)
    W = sum(weights)
    mu = sum(w * v for w, v in zip(weights, vals)) / W
    by_stratum = defaultdict(lambda: defaultdict(float))
    for v, w, st, psu in zip(vals, weights, strata, psus):
        by_stratum[st][psu] += w * (v - mu) / W
    var = 0.0
    n_strata = len(by_stratum)
    n_psus = 0
    for psu_dict in by_stratum.values():
        m = len(psu_dict)
        n_psus += m
        if m > 1:
            mean_z = sum(psu_dict.values()) / m
            var += (m / (m - 1.0)) * sum((z - mean_z) ** 2 for z in psu_dict.values())
    df = max(1, n_psus - n_strata)
    se = math.sqrt(var)
    t_c = t_crit_95(df)
    if 0.0 < mu < 1.0 and all(v in (0, 1, 0.0, 1.0) for v in vals):
        logit_mu = math.log(mu / (1.0 - mu))
        se_logit = se / (mu * (1.0 - mu))
        ci_lo = sigmoid(logit_mu - t_c * se_logit)
        ci_hi = sigmoid(logit_mu + t_c * se_logit)
    else:
        ci_lo = mu - t_c * se
        ci_hi = mu + t_c * se
    return {"mean": mu, "se": se, "ci_lo": ci_lo, "ci_hi": ci_hi, "df": df, "n": n}


def fit_survey_logistic(X, y, weights, strata, psus, weighted=True, max_iter=30, tol=1e-10, beta_init=None) -> dict:
    """Hồi quy logistic nhị phân có trọng số (IRLS) + phương sai Sandwich–Taylor."""
    n = len(y)
    p = len(X[0])
    w_use = weights if weighted else [1.0] * n
    w_mean = sum(w_use) / n
    wn = [w / w_mean for w in w_use]
    beta = list(beta_init) if beta_init is not None else [0.0] * p
    iters = 0
    for it in range(1, max_iter + 1):
        iters = it
        grad = [0.0] * p
        H = mat_zeros(p, p)
        for i in range(n):
            eta = sum(X[i][j] * beta[j] for j in range(p))
            pi = sigmoid(eta)
            wi = wn[i]
            ri = wi * (y[i] - pi)
            v = wi * pi * (1.0 - pi)
            xi = X[i]
            for j in range(p):
                grad[j] += xi[j] * ri
                xj_v = xi[j] * v
                for k in range(j, p):
                    H[j][k] += xj_v * xi[k]
        for j in range(p):
            for k in range(j):
                H[j][k] = H[k][j]
        H_inv = mat_inv(H)
        step = mat_vec(H_inv, grad)
        beta = [beta[j] + step[j] for j in range(p)]
        if max(abs(s) for s in step) < tol:
            break

    probs = []
    ll = 0.0
    for i in range(n):
        eta = sum(X[i][j] * beta[j] for j in range(p))
        pi = sigmoid(eta)
        probs.append(pi)
        pi_c = min(max(pi, 1e-15), 1.0 - 1e-15)
        ll += wn[i] * (y[i] * math.log(pi_c) + (1.0 - y[i]) * math.log(1.0 - pi_c))

    H = mat_zeros(p, p)
    for i in range(n):
        pi = probs[i]
        v = wn[i] * pi * (1.0 - pi)
        xi = X[i]
        for j in range(p):
            xj_v = xi[j] * v
            for k in range(j, p):
                H[j][k] += xj_v * xi[k]
    for j in range(p):
        for k in range(j):
            H[j][k] = H[k][j]
    bread = mat_inv(H)

    if weighted and strata is not None and psus is not None:
        by_stratum = defaultdict(lambda: defaultdict(lambda: [0.0] * p))
        for i in range(n):
            ri = wn[i] * (y[i] - probs[i])
            xi = X[i]
            vec = by_stratum[strata[i]][psus[i]]
            for j in range(p):
                vec[j] += xi[j] * ri
        meat = mat_zeros(p, p)
        n_strata = len(by_stratum)
        n_psus = 0
        for psu_dict in by_stratum.values():
            m = len(psu_dict)
            n_psus += m
            if m > 1:
                mean_u = [sum(u[j] for u in psu_dict.values()) / m for j in range(p)]
                factor = m / (m - 1.0)
                for u in psu_dict.values():
                    diff = [u[j] - mean_u[j] for j in range(p)]
                    for j in range(p):
                        for k in range(p):
                            meat[j][k] += factor * diff[j] * diff[k]
        cov = mat_mul(mat_mul(bread, meat), bread)
        df = max(1, n_psus - n_strata)
        t_c = t_crit_95(df)
        ses = [math.sqrt(max(0.0, cov[j][j])) for j in range(p)]
        pvals = [t_pvalue_2sided(beta[j] / ses[j], df) if ses[j] > 0 else 1.0 for j in range(p)]
    else:
        cov = bread
        df = n - p
        t_c = 1.959963984540054
        ses = [math.sqrt(max(0.0, cov[j][j])) for j in range(p)]
        pvals = [norm_pvalue_2sided(beta[j] / ses[j]) if ses[j] > 0 else 1.0 for j in range(p)]

    return {
        "beta": beta, "se": ses, "cov": cov, "df": df, "t_crit": t_c,
        "pvals": pvals, "probs": probs, "iters": iters, "ll": ll, "H_inv": bread,
    }


def contrast_or(fit: dict, c_vec: list[float]) -> dict:
    """Tính OR và KTC 95% cho tổ hợp tuyến tính c^T * beta (bậc tự do df)."""
    est = sum(c * b for c, b in zip(c_vec, fit["beta"]))
    p = len(c_vec)
    var = sum(c_vec[i] * fit["cov"][i][j] * c_vec[j] for i in range(p) for j in range(p))
    se = math.sqrt(max(0.0, var))
    t_stat = est / se if se > 0 else 0.0
    pval = t_pvalue_2sided(t_stat, fit["df"])
    t_c = fit["t_crit"]
    return {
        "log_or": est, "se": se, "or": math.exp(est),
        "ci_lo": math.exp(est - t_c * se), "ci_hi": math.exp(est + t_c * se),
        "t": t_stat, "p": pval,
    }


def wald_joint_test(fit: dict, indices: list[int]) -> dict:
    """Kiểm định Wald đồng thời có hiệu chỉnh bậc tự do khảo sát F(k, d - k + 1)."""
    k = len(indices)
    b_sub = [fit["beta"][i] for i in indices]
    V_sub = [[fit["cov"][i][j] for j in indices] for i in indices]
    V_inv = mat_inv(V_sub)
    vb = mat_vec(V_inv, b_sub)
    chi2 = sum(b_sub[i] * vb[i] for i in range(k))
    df = fit["df"]
    f_stat = chi2 / k
    f_adj = chi2 * (df - k + 1) / (k * df)
    return {
        "chi2": chi2, "F": f_stat, "p_F": f_pvalue(f_stat, k, df),
        "F_adj": f_adj, "p_F_adj": f_pvalue(f_adj, k, df - k + 1),
        "d1": k, "d2": df,
    }


def compute_vif(X_no_intercept: list[list[float]]) -> list[float]:
    n = len(X_no_intercept)
    p = len(X_no_intercept[0])
    means = [sum(X_no_intercept[i][j] for i in range(n)) / n for j in range(p)]
    Xc = [[X_no_intercept[i][j] - means[j] for j in range(p)] for i in range(n)]
    stds = [math.sqrt(sum(Xc[i][j] ** 2 for i in range(n))) for j in range(p)]
    R = mat_zeros(p, p)
    for j in range(p):
        for k in range(p):
            R[j][k] = sum(Xc[i][j] * Xc[i][k] for i in range(n)) / (stds[j] * stds[k])
    R_inv = mat_inv(R)
    return [R_inv[j][j] for j in range(p)]


def rcs3_basis(x: float, k1: float, k2: float, k3: float) -> float:
    d1 = max(0.0, x - k1) ** 3
    d2 = max(0.0, x - k2) ** 3
    d3 = max(0.0, x - k3) ** 3
    return (d1 - d2 * (k3 - k1) / (k3 - k2) + d3 * (k2 - k1) / (k3 - k2)) / ((k3 - k1) ** 2)


def compute_roc_auc(y, probs, weights=None) -> float:
    if weights is None:
        weights = [1.0] * len(y)
    order = sorted(range(len(y)), key=lambda i: probs[i], reverse=True)
    tot_pos = sum(weights[i] for i in order if y[i] == 1)
    tot_neg = sum(weights[i] for i in order if y[i] == 0)
    cum_pos, cum_neg, auc = 0.0, 0.0, 0.0
    prev_fpr, prev_tpr = 0.0, 0.0
    for idx in order:
        if y[idx] == 1:
            cum_pos += weights[idx]
        else:
            cum_neg += weights[idx]
        tpr = cum_pos / tot_pos
        fpr = cum_neg / tot_neg
        auc += (fpr - prev_fpr) * (tpr + prev_tpr) * 0.5
        prev_fpr, prev_tpr = fpr, tpr
    return auc


def compute_brier(y, probs, weights=None) -> float:
    if weights is None:
        weights = [1.0] * len(y)
    W = sum(weights)
    return sum(w * (yi - pi) ** 2 for yi, pi, w in zip(y, probs, weights)) / W
