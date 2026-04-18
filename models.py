class SanPham:
    def __init__(self, ten: str, gia: float, so_luong: int):
        self.ten = ten
        self.gia = gia
        self.so_luong = so_luong
        self.da_ban = 0 # Thuộc tính theo dõi số lượng đã bán [cite: 159-161]

    def giam_ton_kho(self, so_luong_mua: int = 1) -> bool:
        # 1. Kiểm tra: Kho có đủ hàng không?
        if self.so_luong >= so_luong_mua:
            # 2. Đủ hàng: Cập nhật lại trạng thái của CẢ 2 biến
            self.so_luong -= so_luong_mua  # Trừ đi số hàng trong kho
            self.da_ban += so_luong_mua    # Cộng dồn vào số hàng đã bán
            
            # Báo cáo lên hệ thống máy tính tiền là: Giao dịch thành công
            return True
            
        # 3. Không đủ hàng:
        else:
            # Báo cáo lên hệ thống: Giao dịch thất bại (để máy khỏi trừ tiền khách)
            return False

    def __str__(self):
        # Hàm này giúp hiển thị sản phẩm đẹp hơn khi dùng lệnh print()
        return f"{self.ten} | Giá: {self.gia} VNĐ | Tồn kho: {self.so_luong}"
    
if __name__ == "__main__":
    # Test case 1: Tạo sản phẩm
    sting = SanPham("Nước tăng lực Sting", 10000, 5)
    print(sting)
    
    # Test case 2: Mua thành công
    thanh_cong = sting.giam_ton_kho(1)
    print(f"Mua 1 chai. Trạng thái: {thanh_cong}. Tồn kho còn: {sting.so_luong}")
    
    # Test case 3: Mua lố số lượng (Test phòng thủ)
    that_bai = sting.giam_ton_kho(10)
    print(f"Mua 10 chai. Trạng thái: {that_bai}. Tồn kho còn: {sting.so_luong}")