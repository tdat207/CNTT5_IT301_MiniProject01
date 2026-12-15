"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        if chon == "1":
            bs = input("Biển số: ")
            pin = input("Pin (%): ")
            try:
                loai, ma = tram.xe_den(bs, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {ma} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {ma} vào hàng thường.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "2":
            ma = tram.goi_xe()
            if ma is None:
                print("Không có xe đang chờ.")
            else:
                print(f"Mời xe {ma} vào trụ sạc.")
        elif chon == "3":
            bs = input("Biển số: ")
            try:
                ma = chuan_hoa_bien_so(bs)
                if tram.roi_hang(ma):
                    print(f"Xe {ma} đã rời hàng chờ.")
                else:
                    print(f"Không có xe {ma} trong hàng chờ.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "4":
            uu, th = tram.so_xe_cho()
            print(f"Ưu tiên ({uu}): {noi(tram.hang_uu_tien.to_list())}")
            print(f"Thường ({th}): {noi(tram.hang_thuong.to_list())}")
            print(f"Gần đây: {noi(list(tram.gan_day))}")
        elif chon == "5":
            bs = input("Biển số: ")
            try:
                ma = chuan_hoa_bien_so(bs)
                lich.dat_lich(ma)
                print(f"Đã đặt lịch cho {ma}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "6":
            bs = input("Biển số: ")
            try:
                ma = chuan_hoa_bien_so(bs)
                if lich.huy_lich(ma):
                    print(f"Đã huỷ lịch của {ma}.")
                else:
                    print(f"Không có lịch của {ma}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "7":
            ma = lich.hoan_tac()
            if ma is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {ma}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chon == "8":
            ma = lich.lam_lai()
            if ma is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {ma}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chon == "9":
            s = input("Số kWh: ").strip()
            if not s.isdigit():
                print("Lỗi: Số kWh phải là số nguyên không âm")
            else:
                kwh = int(s)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
        elif chon == "10":
            rows = do_goi_het((20000, 40000, 80000))
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, t1, t2, t3 in rows:
                print(f"{n} | {t1} | {t2} | {t3}")
        elif chon == "0":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()
