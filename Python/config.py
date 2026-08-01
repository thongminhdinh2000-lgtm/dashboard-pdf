# ============================================
# ĐƯỜNG DẪN THƯ MỤC
# ============================================

INPUT_FOLDER = r"D:\ImportData\Input"

DATACLEAN_FOLDER = r"D:\ImportData\DataClean"

PROCESSED_FOLDER = r"D:\ImportData\Processed"

ERROR_FOLDER = r"D:\ImportData\Error"

# ============================================
# THÔNG TIN KẾT NỐI SQL SERVER
# ============================================

SERVER = "ANHTH\\SQL2025_VER01"
DATABASE = "Salesupermarket"

# Windows Authentication
USE_WINDOWS_AUTH = True

USERNAME = ""
PASSWORD = ""

# ============================================
# CẤU HÌNH CÁC LOẠI BÁO CÁO
# ============================================

REPORTS = {

    "DoanhThuChiTiet": {

        # Các cột bắt buộc phải có
        "required_columns": [

            "Ngày xuất",
            "Mã siêu thị",
            "Mã sản phẩm",
            "SL thực xuất",
            "Thành tiền phải thu khách hàng (chưa VAT)",
            "Tên hình thức xuất bán"

        ],

        # Đổi tên cột
        "rename_columns": {

            "Ngày xuất": "NgayXuat",

            "Mã siêu thị": "MaSieuThi",

            "Mã sản phẩm": "MaSanPham",

            "SL thực xuất": "SLThucXuat",

            "Thành tiền phải thu khách hàng (chưa VAT)": "ThanhTienChuaVAT",

            "Tên hình thức xuất bán": "TenHinhThucXuatBan"

        },

        # Kiểu dữ liệu
        "data_types": {

            "NgayXuat": "datetime",

            "MaSieuThi": "string",

            "MaSanPham": "string",

            "SLThucXuat": "float",

            "ThanhTienChuaVAT": "float",

            "TenHinhThucXuatBan": "string"

        },

        # Tên bảng SQL
        "table_name": "DoanhThuChiTiet"

    },

    # ==========================================
    # Sau này thêm báo cáo mới tại đây
    # ==========================================

    "TonKho": {

        "required_columns": [

            "Mã kho",
            "Mã sản phẩm",
            "Tên sản phẩm",
            "Số lượng tồn"

        ],

        "rename_columns": {

            "Mã kho": "MaKho",

            "Mã sản phẩm": "MaSanPham",

            "Tên sản phẩm": "TenSanPham",

            "Số lượng tồn": "SoLuongTon"

        },

        "data_types": {

            "MaKho": "string",

            "MaSanPham": "string",

            "TenSanPham": "string",

            "SoLuongTon": "float"

        },

        "table_name": "TonKho"

    }

}
