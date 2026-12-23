"""Nghiên cứu mở rộng (AI-1): báo cáo mẫu máy bán chạy bằng collections.Counter."""
from collections import Counter
import random
import timeit
from ban_chay import make_sales, sales_report, slow_report


def counter_report(sales, fix_tie_order=True):
    """Tổng hợp số máy bằng Counter; có tùy chọn kiểm chứng thứ tự khi bằng số lượng."""
    dem = Counter()
    bo_qua = []
    for k, (model, qty) in enumerate(sales, 1):
        ma = model.strip().upper()
        so_chu = qty.strip()
        if not ma:
            bo_qua.append(f"Bỏ qua dòng {k}: mã máy trống")
        elif not so_chu.isdigit() or int(so_chu) == 0:
            bo_qua.append(f"Bỏ qua dòng {k}: số lượng '{qty}' không hợp lệ")
        else:
            dem[ma] += int(so_chu)
    if fix_tie_order:
        rows = sorted(dem.items(), key=lambda x: (-x[1], x[0]))
    else:
        rows = dem.most_common()
    return [f"{k}. {ma}: {so_may} máy" for k, (ma, so_may) in enumerate(rows, 1)] + bo_qua


if __name__ == "__main__":
    mau = make_sales()
    ket_qua_chuan = slow_report(mau)
    ket_qua_mc = counter_report(mau, fix_tie_order=False)
    ket_qua_fix = counter_report(mau, fix_tie_order=True)
    print("most_common() khớp bản cũ?:", ket_qua_mc == ket_qua_chuan)
    print("  most_common():", ket_qua_mc[:4])
    print("  chuẩn        :", ket_qua_chuan[:4])
    print("Counter + sorted() khớp bản cũ và sales_report?:",
          ket_qua_fix == ket_qua_chuan == sales_report(mau))

    rng = random.Random(101)
    lon = [(f"M{rng.randint(0, 199):03d}", str(rng.randint(1, 50))) for _ in range(200000)]
    t_moi = timeit.timeit(lambda: sales_report(lon), number=3) / 3 * 1000
    t_cnt = timeit.timeit(lambda: counter_report(lon, fix_tie_order=True), number=3) / 3 * 1000
    print(f"n = 200.000 (200 mẫu): sales_report = {t_moi:.1f} ms | Counter + sorted = {t_cnt:.1f} ms")
