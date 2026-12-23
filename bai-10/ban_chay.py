"""Báo cáo mẫu máy bán chạy của FPT Shop: viết lại hàm cũ chậm, giữ nguyên kết quả."""
import random
import timeit


def make_sales():
    """Có sẵn. Dữ liệu mẫu: các dòng bán (mã mẫu máy, số lượng dạng chữ) theo thứ tự hóa đơn."""
    return [("IP15-128", "2"), ("SS-A55", "1"), ("ip15-128", "1"), ("RN13", "x"), ("SS-A55", "2"),
            ("", "1"), ("OPPO-A3", "3"), ("RN13", "0"), ("RN13", "1")]


def slow_report(sales):
    """Có sẵn. Bản cũ (đúng nhưng chậm): dòng báo cáo theo số máy giảm dần, cùng số theo mã; rồi các dòng bỏ qua."""
    units, skipped = [], []
    for k, (model, qty) in enumerate(sales, 1):
        m, q = model.strip().upper(), qty.strip()
        if not m:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % k)
        elif not q.isdigit() or int(q) == 0:
            skipped.append("Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (k, qty))
        else:
            units.extend([m] * int(q))  # mỗi máy bán ra là một phần tử
    rows = []
    for m in units:
        if all(r[0] != m for r in rows):
            rows.append([m, units.count(m)])  # đếm lại cả list cho mỗi mẫu máy
    for i in range(len(rows) - 1):  # Bubble sort không có cờ
        for j in range(len(rows) - 1 - i):
            a, b = rows[j], rows[j + 1]
            if (-a[1], a[0]) > (-b[1], b[0]):
                rows[j], rows[j + 1] = b, a
    return ["%d. %s: %d máy" % (k, m, c) for k, (m, c) in enumerate(rows, 1)] + skipped


def _merge_sort_rows(rows):
    """Sắp xếp trộn O(m log m) theo số máy giảm dần, cùng số theo mã tăng dần."""
    if len(rows) <= 1:
        return rows
    giua = len(rows) // 2
    trai = _merge_sort_rows(rows[:giua])
    phai = _merge_sort_rows(rows[giua:])
    ket_qua = []
    i = j = 0
    while i < len(trai) and j < len(phai):
        a, b = trai[i], phai[j]
        if (-a[1], a[0]) <= (-b[1], b[0]):
            ket_qua.append(a)
            i += 1
        else:
            ket_qua.append(b)
            j += 1
    ket_qua.extend(trai[i:])
    ket_qua.extend(phai[j:])
    return ket_qua


def sales_report(sales):
    """Bản mới: cùng kết quả với slow_report trên mọi đầu vào, nhanh hơn nhiều."""
    tong_theo_ma = {}
    bo_qua = []
    for k, (model, qty) in enumerate(sales, 1):
        ma = model.strip().upper()
        so_chu = qty.strip()
        if not ma:
            bo_qua.append(f"Bỏ qua dòng {k}: mã máy trống")
        elif not so_chu.isdigit() or int(so_chu) == 0:
            bo_qua.append(f"Bỏ qua dòng {k}: số lượng '{qty}' không hợp lệ")
        else:
            so_luong = int(so_chu)
            tong_theo_ma[ma] = tong_theo_ma.get(ma, 0) + so_luong
    rows = _merge_sort_rows(list(tong_theo_ma.items()))
    return [f"{k}. {ma}: {so_may} máy" for k, (ma, so_may) in enumerate(rows, 1)] + bo_qua


def add_sale(sales, model, qty):
    """Có sẵn. Thêm một dòng bán (chưa kiểm tra, báo cáo sẽ kiểm tra); trả số dòng."""
    sales.append((model, qty))
    return len(sales)


def benchmark(sizes=(500, 1000, 2000)):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới): n dòng bán ngẫu nhiên của 50 mẫu máy (hạt giống 10)."""
    ket_qua = []
    mau_may = [f"M{i:02d}" for i in range(50)]
    for n in sizes:
        rng = random.Random(10)
        du_lieu = [(rng.choice(mau_may), str(rng.randint(1, 5))) for _ in range(n)]
        ms_cu = timeit.timeit(lambda: slow_report(du_lieu), number=5) / 5 * 1000
        ms_moi = timeit.timeit(lambda: sales_report(du_lieu), number=5) / 5 * 1000
        ket_qua.append((n, ms_cu, ms_moi))
    return ket_qua
