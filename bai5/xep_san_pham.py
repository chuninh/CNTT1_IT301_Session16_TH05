
"""Xếp sản phẩm Điện Máy Xanh bằng ba thuật toán."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Dữ liệu mẫu: [mã, tên, giá]."""
    return [
        ["DMX104", "Nồi cơm điện", 1290],
        ["DMX101", "Quạt đứng", 690],
        ["DMX107", "Máy xay sinh tố", 890],
        ["DMX102", "Bàn ủi hơi nước", 690],
        ["DMX110", "Lò vi sóng", 2190]
    ]


def add_product(products, code, name, price_text):
    """Kiểm tra và thêm sản phẩm vào danh sách."""
    code = str(code).strip().upper()
    name = str(name).strip()

    # Kiểm tra định dạng mã sản phẩm.
    if len(code) != 6 or not code.startswith("DMX") or not code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    # Kiểm tra mã đã tồn tại.
    for product in products:
        if product[0] == code:
            raise ValueError(f"Mã đã có: {code}")

    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    # Chỉ chấp nhận số nguyên.
    try:
        price = int(price_text)
    except (ValueError, TypeError):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([code, name, price])
    return code


def sort_products(products, algorithm):
    """Trả về danh sách mới đã xếp và số phép so sánh."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Tạo bản sao, không sửa danh sách gốc.
    result = [product[:] for product in products]
    comparisons = 0
    n = len(result)

    # Khóa so sánh: giá tăng dần, mã tăng dần.
    def key(product):
        return product[2], product[0]

    if algorithm == "selection":
        # Selection Sort.
        for i in range(n - 1):
            min_index = i

            for j in range(i + 1, n):
                comparisons += 1
                if key(result[j]) < key(result[min_index]):
                    min_index = j

            if min_index != i:
                result[i], result[min_index] = result[min_index], result[i]

    elif algorithm == "bubble":
        # Bubble Sort có cờ dừng sớm.
        for i in range(n - 1):
            swapped = False

            for j in range(n - 1 - i):
                comparisons += 1

                if key(result[j]) > key(result[j + 1]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

            if not swapped:
                break

    else:
        # Insertion Sort.
        for i in range(1, n):
            current = result[i]
            j = i - 1

            while j >= 0:
                comparisons += 1

                if key(result[j]) > key(current):
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break

            result[j + 1] = current

    return result, comparisons


def bench(sizes):
    """Đo thời gian ba thuật toán bằng timeit."""
    rng = random.Random(5)
    rows = []

    for n in sizes:
        # Dựng dữ liệu ngoài phần tính giờ.
        products = [
            [f"DMX{i:04d}", f"Sản phẩm {i}", rng.randint(10, 100000)]
            for i in range(n)
        ]

        row = [n]

        for algorithm in ALGORITHMS:
            # sort_products tự tạo bản sao dữ liệu.
            elapsed = timeit.timeit(
                lambda: sort_products(products, algorithm),
                number=1
            )
            row.append(elapsed * 1000)

        rows.append(tuple(row))

    return rows
