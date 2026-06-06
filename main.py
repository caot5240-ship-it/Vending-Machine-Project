from machine import MayBanHang
from models import SanPham

def khoi_tao_du_lieu(may):
    may.them_san_pham(SanPham("SP01", "Sting dau", 10000, 5))
    may.them_san_pham(SanPham("SP02", "Coca Cola", 12000, 12))
    may.them_san_pham(SanPham("SP03", "Pepsi", 11000, 8))
    may.them_san_pham(SanPham("SP04", "Banh snack", 15000, 0)) 

def hien_menu():
    print("\n" + "="*10 + " MAY BAN HANG " + "="*10)
    print("1. Xem danh sach san pham")
    print("2. Mua hang")
    print("3. Xem san pham sap het hang")
    print("4. Xuat bao cao")
    print("5. Thoat")
    print("6. Xoa san pham")
    print("7. Xem tong doanh thu")
    print("8. Xem tong so luong ban")
    print("="*34)

def main():
    may = MayBanHang()
    khoi_tao_du_lieu(may)

    while True:
        hien_menu()
        chon = input("👉 Nhap lua chon (1-8): ").strip()

        if chon == "1":
            may.hien_thi_danh_sach()

        elif chon == "2":
            ma = input("🛒 Nhap ma hoac ten san pham can mua: ")
            
            sp_can_mua = may.tim_san_pham(ma)
            if sp_can_mua is None:
                print(f"❌ Loi: San pham '{ma}' khong ton tai trong he thong!")
                continue 
                
            if sp_can_mua.so_luong <= 0:
                print(f"❌ Loi: San pham '{sp_can_mua.ten_sp}' da het hang!")
                continue 

            print(f"💡 San pham {sp_can_mua.ten_sp} co gia la: {sp_can_mua.gia:,.0f} VND")
            tien = input("💵 Nhap so tien ban dua: ")

            try:
                tien = float(tien)
                ket_qua = may.xu_ly_giao_dich(ma, tien)
                print(ket_qua)
            except ValueError:
                print("❌ So tien khong hop le (Vui long nhap so)!")

        elif chon == "3":
            muc = input("⚠️ Nhap muc canh bao (mac dinh = 10, bam Enter de bo qua): ")
            if muc == "":
                may.hien_thi_hang_ton_thap()
            else:
                try:
                    may.hien_thi_hang_ton_thap(int(muc))
                except ValueError:
                    print("❌ Gia tri khong hop le!")

        elif chon == "4":
            may.xuat_bao_cao()

        elif chon == "5":
            print("👋 Tam biet! Chao mung ban quay lai.")
            break
            
        elif chon == "6":
            ma_xoa = input("🗑️ Nhap ma hoac ten san pham can xoa: ").strip()
            may.xoa_san_pham(ma_xoa)
            
        elif chon == "7":
            may.hien_thi_tong_tien_ban_duoc()
            
        elif chon == "8":
            may.hien_thi_tong_so_luong_ban_duoc()

        else:
            print("❌ Lua chon khong hop le! Vui long chon tu 1 den 8.")

if __name__ == "__main__":
    main()