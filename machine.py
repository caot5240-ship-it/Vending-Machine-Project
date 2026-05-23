from typing import List
from models import SanPham

class MayBanHang:
    def __init__(self):
        self.danh_sach_san_pham: List[SanPham] = []
        self.tong_tien_thu_duoc = 0.0

    def them_san_pham(self, sp: SanPham):
        self.danh_sach_san_pham.append(sp)

    def hien_thi_danh_sach(self):
        print("\n=== DANH SACH SAN PHAM TRONG MAY ===")
        print(f"{'Ma SP':<8} | {'Ten San Pham':<20} | {'Gia':<12} | {'Da Ban':<10} | {'Ton Kho':<10}")
        print("-" * 76)
        for sp in self.danh_sach_san_pham:
            print(f"{sp.ma_sp:<8} | {sp.ten_sp:<20} | {sp.gia:<12,.0f} | {sp.da_ban:<10} | {sp.so_luong:<10}")

    def hien_thi_hang_ton_thap(self, muc_canh_bao: int = 10):
        print(f"\n=== SAN PHAM SAP HET HANG: TON KHO < {muc_canh_bao} ===")
        co_hang_ton_thap = False
        for sp in self.danh_sach_san_pham:
            if sp.so_luong < muc_canh_bao:
                print(sp)
                co_hang_ton_thap = True
        if not co_hang_ton_thap:
            print("Khong co san pham nao sap het hang.")

    def tim_san_pham(self, ma_hoac_ten_sp: str):
        tu_khoa = ma_hoac_ten_sp.strip().lower()
        for sp in self.danh_sach_san_pham:
            if sp.ma_sp.strip().lower() == tu_khoa or sp.ten_sp.strip().lower() == tu_khoa:
                return sp
        return None

    def xu_ly_giao_dich(self, ma_hoac_ten_sp: str, tien_khach_dua: float) -> str:
        san_pham = self.tim_san_pham(ma_hoac_ten_sp)
        if san_pham is None:
            return f"Loi: San pham '{ma_hoac_ten_sp}' khong ton tai trong he thong!"
        if san_pham.so_luong <= 0:
            return f"Loi: San pham '{san_pham.ten_sp}' da het hang!"
        if tien_khach_dua < san_pham.gia:
            tien_thieu = san_pham.gia - tien_khach_dua
            return f"Loi: Khong du tien mua '{san_pham.ten_sp}'. Con thieu {tien_thieu:,.0f} VND."
        if not san_pham.giam_ton_kho(1):
            return "Loi he thong: Khong the cap nhat so luong ton kho!"

        self.tong_tien_thu_duoc += san_pham.gia
        tien_thua = tien_khach_dua - san_pham.gia
        return f"Giao dich thanh cong!\nBan da mua: {san_pham.ten_sp}\nTien thoi lai: {tien_thua:,.0f} VND"

    def xuat_bao_cao(self, ten_file: str = "bao_cao_may_ban_hang.txt"):
        with open(ten_file, "w", encoding="utf-8") as file:
            file.write("=== BAO CAO TON KHO MAY BAN HANG ===\n")
            file.write(f"{'Ma SP':<8} | {'Ten San Pham':<20} | {'Gia':<12} | {'Da Ban':<10} | {'Ton Kho':<10}\n")
            file.write("-" * 76 + "\n")
            for sp in self.danh_sach_san_pham:
                file.write(f"{sp.ma_sp:<8} | {sp.ten_sp:<20} | {sp.gia:<12,.0f} | {sp.da_ban:<10} | {sp.so_luong:<10}\n")
            file.write("-" * 76 + "\n")
            file.write(f"Tong doanh thu: {self.tong_tien_thu_duoc:,.0f} VND\n")
        print(f"Da xuat bao cao ra file: {ten_file}")
#Test
if __name__ == "__main__":
    may = MayBanHang()
    may.them_san_pham(SanPham("SP01", "Sting dau", 10000, 5))
    may.them_san_pham(SanPham("SP02", "Coca Cola", 12000, 12))
    may.them_san_pham(SanPham("SP04", "Banh snack", 15000, 0))

    print("\n=== TEST GIAO DICH ===")
    print("[Test 1]", may.xu_ly_giao_dich("SP04", 20000)) #hết hàng
    print("-" * 50)
    print("[Test 2]", may.xu_ly_giao_dich("SP01", 4000))  #thiếu tiền
    print("-" * 50)
    print("[Test 3]", may.xu_ly_giao_dich("Coca Cola", 20000)) #Mua thành công
    
    may.xuat_bao_cao()