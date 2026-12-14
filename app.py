MUC_PHAT = 10000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False


def xem_dang_muon():
    dang_muon = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            dang_muon += 1
            print(f"Ma: {tb['ma']} | Ten: {tb['ten']} | Nguoi muon: {tb['nguoi_muon']} | So ngay: {tb['so_ngay']}")
    return dang_muon

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return 0
    return -1

if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")