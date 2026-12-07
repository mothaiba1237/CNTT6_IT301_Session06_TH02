import re

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Tạo phòng chiếu rows hàng, cols ghế mỗi hàng; mỗi hàng là list riêng."""
    if (
        type(rows) is not int
        or type(cols) is not int
        or not 1 <= rows <= 26
        or not 1 <= cols <= 30
    ):
        raise ValueError("Kích thước phòng không hợp lệ")

    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ ghế."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi tên ghế thành chỉ số hàng và ghế, tính từ 0."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    seat_text = text.strip().upper()

    # Tên ghế gồm đúng một chữ cái và một số nguyên.
    match = re.fullmatch(r"([A-Z])([0-9]+)", seat_text)

    if match is None:
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(match.group(1)) - ord("A")
    col_index = int(match.group(2)) - 1

    if (
        not 0 <= row_index < len(hall)
        or not 0 <= col_index < len(hall[0])
    ):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_index, col_index


def book(hall, text):
    """Đặt ghế và trả về tên ghế chuẩn."""
    row_index, col_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")

    hall[row_index][col_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế và trả về tên ghế chuẩn."""
    row_index, col_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")

    hall[row_index][col_index] = "."
    return seat_name


def free_count(hall):
    """Trả về số ghế trống và tổng số ghế."""
    total = 0
    free = 0

    for row in hall:
        total += len(row)
        free += row.count(".")

    return free, total


def find_block(hall, k):
    """Tìm khối k ghế trống liền nhau đầu tiên."""
    if type(k) is not int or k <= 0:
        return None

    for row_index, row in enumerate(hall):
        consecutive = 0
        start_index = 0

        for col_index, seat in enumerate(row):
            if seat == ".":
                if consecutive == 0:
                    start_index = col_index

                consecutive += 1

                if consecutive == k:
                    first_seat = f"{chr(65 + row_index)}{start_index + 1}"
                    last_seat = f"{chr(65 + row_index)}{col_index + 1}"
                    return first_seat, last_seat
            else:
                consecutive = 0

    return None
