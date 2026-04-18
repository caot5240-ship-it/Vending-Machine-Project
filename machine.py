from typing import List
# Ráp nối tầng Dữ liệu vào tầng Logic
from models import SanPham 

class MayBanHang:
    def __init__(self):
        # Đây là cái tủ chứa hàng của máy
        self.danh_sach_san_pham: List[SanPham] = [] 
        self.tong_tien_thu_duoc = 0.0

    def them_san_pham(self, sp: SanPham):
        self.danh_sach_san_pham.append(sp)

    def hien_thi_hang_ton_thap(self):
        # TODO: Thành viên B tự code
        # Lọc và in ra các sản phẩm có số lượng < 10
        pass

    def xu_ly_giao_dich(self, ten_sp_muon_mua: str, tien_khach_dua: float) -> str:
        # TODO: Thành viên B code luồng giao dịch ở đây
        # 1. Dùng vòng lặp tìm tên sản phẩm trong self.danh_sach_san_pham
        # 2. Nếu tìm thấy: Kiểm tra tien_khach_dua >= sp.gia không?
        # 3. Nếu đủ tiền: Gọi hàm sp.giam_ton_kho(1) của file kia.
        # 4. Nếu giảm kho thành công: Cộng tiền vào self.tong_tien_thu_duoc, tính tiền thừa và return thông báo.
        # 5. Nếu thất bại ở bước nào, return câu báo lỗi tương ứng.
        pass