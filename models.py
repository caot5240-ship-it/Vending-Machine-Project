class SanPham:
    def __init__(self, ma_sp: str, ten_sp: str, gia: float, so_luong: int):
        self.ma_sp = ma_sp   
        self.ten_sp = ten_sp
        self.gia = gia
        self.so_luong = so_luong
        self.da_ban = 0

    def giam_ton_kho(self, so_luong_mua: int = 1) -> bool:
        if so_luong_mua <= 0 or self.so_luong < so_luong_mua:
            return False
        self.so_luong -= so_luong_mua
        self.da_ban += so_luong_mua
        return True

    def __str__(self) -> str:
        return (
            f"{self.ma_sp:<8} | {self.ten_sp:<20} | "
            f"Gia: {self.gia:,.0f} VND | "
            f"Da ban: {self.da_ban:<3} | Ton kho: {self.so_luong}"
        )

def ghi_bao_cao_ton_kho(danh_sach_sp: list, ten_file: str = "bao_cao_ton_kho.txt"):
    with open(ten_file, "w", encoding="utf-8") as file:
        file.write("=== BÁO CÁO TỒN KHO MÁY BÁN HÀNG ===\n")
        # thêm Mã SP vào khung
        file.write(f"{'Mã SP':<8} | {'Tên Sản Phẩm':<20} | {'Đã Bán':<10} | {'Tồn Kho':<10}\n")
        file.write("-" * 55 + "\n")
        
        for sp in danh_sach_sp:
            # FIX: Dùng sp.ma_sp và sp.ten_sp
            file.write(f"{sp.ma_sp:<8} | {sp.ten_sp:<20} | {sp.da_ban:<10} | {sp.so_luong:<10}\n")
            
    print(f"Đã xuất báo cáo ra file: {ten_file}")

if __name__ == "__main__":
    # FIX: Bổ sung mã sản phẩm SP01, SP02 vào khu vực test
    sting = SanPham("SP01", "Sting dâu", 10000, 5)
    coca = SanPham("SP02", "Coca Cola", 12000, 10)
    
    sting.giam_ton_kho(2)
    coca.giam_ton_kho(1)
    
    danh_sach_hien_tai = [sting, coca]
    ghi_bao_cao_ton_kho(danh_sach_hien_tai)