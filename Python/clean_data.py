import os
import pandas as pd
from datetime import datetime
from config import (
    REPORTS,
    DATACLEAN_FOLDER
)
def clean_dataframe(report_name, df):
    """
    Làm sạch dữ liệu theo từng loại báo cáo
    """
    config = REPORTS[report_name]

    # ==============================
    # Chỉ giữ các cột cần thiết
    # ==============================
    required_columns = config["required_columns"]
    df = df[required_columns + ["NguonFile"]].copy()
    # ==============================
    # Đổi tên cột
    # ==============================
    df.rename(
        columns=config["rename_columns"],
        inplace=True
    )
    # ==============================
    # Xóa dòng trống hoàn toàn
    # ==============================
    df.dropna(how="all", inplace=True)

    # ==============================
    # Chuẩn dữ liệu theo kiểu
    # ==============================
    for column, dtype in config["data_types"].items():
        if column not in df.columns:
            continue
        # ----------------------------
        # String
        # ----------------------------
        if dtype == "string":
            df[column] = (
                df[column]
                .astype(str)
                .str.strip()
            )
            df[column] = df[column].replace(
                ["nan", "None"],
                ""
            )
        # ----------------------------
        # Datetime
        # ----------------------------
        elif dtype == "datetime":
            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )
        # ----------------------------
        # Float
        # ----------------------------
        elif dtype == "float":
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )
        # ----------------------------
        # Int
        # ----------------------------

        elif dtype == "int":
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            ).astype("Int64")

    # ==============================
    # Xóa dòng trống của các cột bắt buộc
    # ==============================
    first_column = list(config["rename_columns"].values())[0]
    df = df.dropna(subset=[first_column])
    # ==============================
    # Xóa dữ liệu trùng
    # ==============================
    df.drop_duplicates(inplace=True)
    # ==============================
    # Thêm ngày nhập
    # ==============================
    df["NgayNhap"] = datetime.now()
    return df
def save_clean_file(report_name, df):
    """
    Lưu file sau khi làm sạch
    """
    output_file = os.path.join(
        DATACLEAN_FOLDER,
        f"{report_name}.xlsx"
    )
    df.to_excel(
        output_file,
        index=False
    )
    print(f"Đã lưu: {output_file}")
    return output_file
def clean_all_reports(merged_data):
    """
    Làm sạch toàn bộ báo cáo
    """
    clean_files = {}
    for report_name, info in merged_data.items():
        print("=" * 60)
        print(f"Làm sạch: {report_name}")
        df = info["data"]
        clean_df = clean_dataframe(
            report_name,
            df
        )
        output_file = save_clean_file(
            report_name,
            clean_df
        )
        clean_files[report_name] = {
            "data": clean_df,
            "file": output_file,
            "source_files": info["files"]
        }
        print(f"Số dòng: {len(clean_df)}")
    return clean_files
