class SanPham:
    def __init__(self, ten: str, gia: float, so_luong: int):
        self.ten = ten
        self.gia = gia
        self.so_luong = so_luong
        self.da_ban = 0 

    # Xử lý logic
    def giam_ton_kho(self, so_luong_mua: int = 1) -> bool:
        if self.so_luong >= so_luong_mua:
            self.so_luong -= so_luong_mua 
            self.da_ban += so_luong_mua    
            return True
        return False

    # hiện thị
    def __str__(self):
        return f"{self.ten} | Giá: {self.gia} VNĐ | Tồn kho: {self.so_luong}"

# xuất file
def ghi_bao_cao_ton_kho(danh_sach_sp: list, ten_file: str = "bao_cao_ton_kho.txt"):
    with open(ten_file, "w", encoding="utf-8") as file:
        file.write("=== BÁO CÁO TỒN KHO MÁY BÁN HÀNG ===\n")
        file.write(f"{'Tên Sản Phẩm':<20} | {'Đã Bán':<10} | {'Tồn Kho':<10}\n")
        file.write("-" * 46 + "\n")
        
        for sp in danh_sach_sp:
            file.write(f"{sp.ten:<20} | {sp.da_ban:<10} | {sp.so_luong:<10}\n")
            
    print(f"Đã xuất báo cáo ra file: {ten_file}")

if __name__ == "__main__":
    # test cases
    sting = SanPham("Sting dâu", 10000, 5)
    coca = SanPham("Coca Cola", 12000, 10)
    
    sting.giam_ton_kho(2)
    coca.giam_ton_kho(1)
    
    danh_sach_hien_tai = [sting, coca]
    ghi_bao_cao_ton_kho(danh_sach_hien_tai)