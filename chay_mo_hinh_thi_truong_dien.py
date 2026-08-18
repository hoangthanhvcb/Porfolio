import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.diagnostic import acorr_breusch_godfrey, het_breuschpagan
from statsmodels.stats.stattools import durbin_watson


warnings.filterwarnings("ignore", category=FutureWarning)

INPUT = Path("Du_lieu_thi_truong_dien_mo_rong_IIP_2021-6T2026.xlsx")
OUTPUT = Path("ket_qua_mo_hinh_thi_truong_dien_IIP_2021_6T2026.md")


def stars(p_value):
    if p_value < 0.01:
        return "***"
    if p_value < 0.05:
        return "**"
    if p_value < 0.1:
        return "*"
    return ""


def fmt(x, digits=4):
    if pd.isna(x):
        return ""
    return f"{x:.{digits}f}"


def model_table(result):
    rows = []
    for name in result.params.index:
        rows.append(
            {
                "Bien": name,
                "He_so": result.params[name],
                "Sai_so_chuan": result.bse[name],
                "t_z": result.tvalues[name],
                "p_value": result.pvalues[name],
                "Y_nghia": stars(result.pvalues[name]),
            }
        )
    return pd.DataFrame(rows)


def markdown_table(df, digits=4):
    out = df.copy()
    for col in out.columns:
        if pd.api.types.is_numeric_dtype(out[col]):
            out[col] = out[col].map(lambda v: fmt(v, digits))
    out = out.fillna("").astype(str)
    headers = list(out.columns)
    rows = out.values.tolist()
    widths = [
        max(len(str(header)), *(len(str(row[i])) for row in rows)) if rows else len(str(header))
        for i, header in enumerate(headers)
    ]

    def render_row(values):
        return "| " + " | ".join(str(value).ljust(widths[i]) for i, value in enumerate(values)) + " |"

    separator = "| " + " | ".join("-" * width for width in widths) + " |"
    return "\n".join([render_row(headers), separator] + [render_row(row) for row in rows])


def run_ols(y, x, data, cov_type="HC1"):
    X = sm.add_constant(data[x])
    return sm.OLS(data[y], X, missing="drop").fit(cov_type=cov_type)


def main():
    df = pd.read_excel(INPUT, sheet_name="Du_lieu_mo_rong_IIP")
    df["Nam"] = df["Thoi_gian"].dt.year
    df["ln_tieu_thu"] = np.log(df["San_luong_tieu_thu_ty_kWh"])
    df["ln_san_xuat"] = np.log(df["San_luong_san_xuat_ty_kWh"])
    df["ln_gia"] = np.log(df["Gia_dien_binh_quan_thang_VND_kWh"])
    df["ln_cung"] = np.log(df["Tong_cung_so_cap_ty_kWh"])
    df["tieu_thu_yoy_pct"] = df["San_luong_tieu_thu_ty_kWh"].pct_change(12, fill_method=None) * 100
    df["san_xuat_yoy_pct"] = df["San_luong_san_xuat_ty_kWh"].pct_change(12, fill_method=None) * 100
    df["d_ln_tieu_thu"] = df["ln_tieu_thu"].diff(12) * 100
    df["d_ln_san_xuat"] = df["ln_san_xuat"].diff(12) * 100

    # Main estimation sample: complete consumption data through 2025.
    demand = df[
        (df["Nam"] <= 2025)
        & df[
            [
                "ln_tieu_thu",
                "ln_gia",
                "CDD24",
                "Tang_truong_IIP_yoy_pct",
                "Tang_truong_GDP_thuc_quy_yoy_pct",
                "Xu_the_t",
            ]
        ].notna().all(axis=1)
    ].copy()

    production = df[
        df[
            [
                "ln_san_xuat",
                "ln_gia",
                "CDD24",
                "Tang_truong_IIP_yoy_pct",
                "Tang_truong_GDP_thuc_quy_yoy_pct",
                "Xu_the_t",
            ]
        ].notna().all(axis=1)
    ].copy()

    yoy_demand = demand.dropna(subset=["d_ln_tieu_thu"]).copy()
    yoy_production = production.dropna(subset=["d_ln_san_xuat"]).copy()

    month_dummies_demand = pd.get_dummies(demand["Thang"].astype(str), prefix="thang", drop_first=True, dtype=float)
    demand_fe = pd.concat([demand.reset_index(drop=True), month_dummies_demand.reset_index(drop=True)], axis=1)
    month_cols = list(month_dummies_demand.columns)

    models = {}
    models["M1_cau_co_ban"] = run_ols(
        "ln_tieu_thu",
        ["Xu_the_t", "ln_gia", "CDD24", "Tang_truong_IIP_yoy_pct"],
        demand,
    )
    models["M2_cau_them_GDP"] = run_ols(
        "ln_tieu_thu",
        ["Xu_the_t", "ln_gia", "CDD24", "Tang_truong_IIP_yoy_pct", "Tang_truong_GDP_thuc_quy_yoy_pct"],
        demand,
    )
    models["M3_cau_hieu_ung_thang"] = run_ols(
        "ln_tieu_thu",
        ["Xu_the_t", "ln_gia", "Tang_truong_IIP_yoy_pct"] + month_cols,
        demand_fe,
    )
    models["M4_tang_truong_cau_yoy"] = run_ols(
        "d_ln_tieu_thu",
        ["ln_gia", "CDD24", "Tang_truong_IIP_yoy_pct", "Tang_truong_GDP_thuc_quy_yoy_pct"],
        yoy_demand,
    )
    models["M5_san_xuat"] = run_ols(
        "ln_san_xuat",
        ["Xu_the_t", "ln_gia", "CDD24", "Tang_truong_IIP_yoy_pct", "Tang_truong_GDP_thuc_quy_yoy_pct"],
        production,
    )
    models["M6_tang_truong_san_xuat_yoy"] = run_ols(
        "d_ln_san_xuat",
        ["ln_gia", "CDD24", "Tang_truong_IIP_yoy_pct", "Tang_truong_GDP_thuc_quy_yoy_pct"],
        yoy_production,
    )

    summary_rows = []
    diagnostics_rows = []
    for name, result in models.items():
        summary_rows.append(
            {
                "Mo_hinh": name,
                "N": int(result.nobs),
                "R2": result.rsquared,
                "Adj_R2": result.rsquared_adj,
                "AIC": result.aic,
                "BIC": result.bic,
            }
        )
        try:
            bp = het_breuschpagan(result.resid, result.model.exog)
            bg = acorr_breusch_godfrey(result, nlags=1)
            diagnostics_rows.append(
                {
                    "Mo_hinh": name,
                    "Durbin_Watson": durbin_watson(result.resid),
                    "Breusch_Pagan_p": bp[1],
                    "BG_lag1_p": bg[1],
                }
            )
        except Exception:
            diagnostics_rows.append(
                {
                    "Mo_hinh": name,
                    "Durbin_Watson": np.nan,
                    "Breusch_Pagan_p": np.nan,
                    "BG_lag1_p": np.nan,
                }
            )

    corr_cols = [
        "ln_tieu_thu",
        "ln_san_xuat",
        "ln_gia",
        "CDD24",
        "Tang_truong_IIP_yoy_pct",
        "Tang_truong_GDP_thuc_quy_yoy_pct",
        "Nhiet_do_dai_dien_VN_C",
    ]
    corr = df[corr_cols].corr(numeric_only=True)

    lines = []
    lines.append("# Kết quả chạy mô hình thị trường điện và IIP 2021-6T2026")
    lines.append("")
    lines.append("## 1. Mẫu dữ liệu")
    lines.append("")
    lines.append(f"- Mẫu cầu điện: {len(demand)} tháng có đủ dữ liệu, từ {demand.Thoi_gian.min():%m/%Y} đến {demand.Thoi_gian.max():%m/%Y}.")
    lines.append(f"- Mẫu sản xuất điện: {len(production)} tháng, từ {production.Thoi_gian.min():%m/%Y} đến {production.Thoi_gian.max():%m/%Y}.")
    lines.append("- Ký hiệu ý nghĩa thống kê: *** p<0,01; ** p<0,05; * p<0,10.")
    lines.append("- Các mô hình OLS dùng sai số chuẩn robust HC1.")
    lines.append("")
    lines.append("## 2. Tóm tắt độ phù hợp mô hình")
    lines.append("")
    lines.append(markdown_table(pd.DataFrame(summary_rows), 4))
    lines.append("")
    lines.append("## 3. Kết quả hệ số")
    lines.append("")
    for name, result in models.items():
        lines.append(f"### {name}")
        lines.append("")
        lines.append(markdown_table(model_table(result), 4))
        lines.append("")
    lines.append("## 4. Kiểm định chẩn đoán")
    lines.append("")
    lines.append(markdown_table(pd.DataFrame(diagnostics_rows), 4))
    lines.append("")
    lines.append("## 5. Ma trận tương quan")
    lines.append("")
    lines.append(markdown_table(corr.reset_index().rename(columns={"index": "Bien"}), 3))
    lines.append("")
    lines.append("## 6. Diễn giải ngắn")
    lines.append("")
    lines.append("- Biến xu thế thời gian có ý nghĩa rất mạnh trong mô hình cầu điện, cho thấy tiêu thụ điện tăng theo thời gian ngay cả khi kiểm soát giá, nhiệt độ và IIP.")
    lines.append("- CDD24 có hệ số dương và có ý nghĩa thống kê trong mô hình cầu cơ bản, xác nhận vai trò của nhu cầu làm mát đối với tiêu thụ điện.")
    lines.append("- Giá điện không có ý nghĩa thống kê ổn định trong các mô hình cầu. Không nên suy luận độ co giãn giá từ bộ dữ liệu này vì giá điện là giá điều tiết và chỉ thay đổi theo vài nấc.")
    lines.append("- IIP có quan hệ cùng chiều với sản xuất và tiêu thụ điện, nhưng ý nghĩa thống kê phụ thuộc đặc tả mô hình. Khi dùng biến xu thế hoặc hiệu ứng tháng, phần giải thích riêng của IIP giảm.")
    lines.append("- Mô hình tăng trưởng yoy có R2 thấp hơn mô hình log-level, hàm ý phần lớn khả năng giải thích trong dữ liệu đến từ xu thế dài hạn và mùa vụ.")
    lines.append("- Các kiểm định cho thấy có khả năng tự tương quan/phương sai thay đổi ở một số mô hình, vì vậy nên dùng sai số chuẩn robust hoặc HAC/Newey-West nếu viết bài nghiên cứu chính thức.")
    lines.append("")

    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(OUTPUT)
    print(pd.DataFrame(summary_rows).round(4).to_string(index=False))


if __name__ == "__main__":
    main()
