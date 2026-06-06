from typing import List
from models import SanPham

class MayBanHang:
    def __init__(self):
        self.danh_sach_san_pham: List[SanPham] = []
        self.tong_tien_thu_duoc = 0.0
        self.tong_so_luong_ban_duoc = 0 # Biến đếm số lượng độc lập

    def them_san_pham(self, sp: SanPham):
        self.danh_sach_san_pham.append(sp)

    # --- TÍNH NĂNG MỚI: XÓA SẢN PHẨM ---
    def xoa_san_pham(self, ma_hoac_ten_sp: str) -> bool:
        sp = self.tim_san_pham(ma_hoac_ten_sp)
        if sp:
            self.danh_sach_san_pham.remove(sp)
            print(f"✅ Da xoa san pham '{sp.ten_sp}' khoi danh sach.")
            return True
        print(f"❌ Loi: Khong tim thay san pham '{ma_hoac_ten_sp}' de xoa.")
        return False

    # --- TÍNH NĂNG MỚI: DOANH THU & SỐ LƯỢNG ---
    def hien_thi_tong_tien_ban_duoc(self):
        print(f"\n💰 Tong so tien ban duoc cua may: {self.tong_tien_thu_duoc:,.0f} VND")

    def hien_thi_tong_so_luong_ban_duoc(self):
        print(f"📦 Tong so luong san pham ban duoc cua may: {self.tong_so_luong_ban_duoc}")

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
        return sp if sp else None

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

        # --- FIX BUG: CỘNG TIỀN VÀ CỘNG CẢ SỐ LƯỢNG Ở ĐÂY ---
        self.tong_tien_thu_duoc += san_pham.gia
        self.tong_so_luong_ban_duoc += 1 
        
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