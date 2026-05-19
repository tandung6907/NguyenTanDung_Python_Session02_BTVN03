# INPUT:
#   - full_name   : chuỗi ký tự (họ và tên bệnh nhân)
#   - age         : số nguyên (tuổi bệnh nhân, hợp lệ: 0–150)
#
# OUTPUT:
#   - Phiếu khám bệnh điện tử gồm: Tên | Tuổi | Kết quả phân luồng
#   - Hoặc thông báo lỗi nếu dữ liệu không hợp lệ (không in phiếu)
#
# PSEUDOCODE:
#   1. Nhập full_name, age từ bàn phím
#   2. Kiểm tra lỗi (edge cases):
#      a. Nếu full_name rỗng hoặc chỉ toàn khoảng trắng -> LỖI, kết thúc
#      b. Nếu age không phải số nguyên -> LỖI, kết thúc
#      c. Nếu age < 0 hoặc age > 150 -> LỖI, kết thúc
#   3. Phân luồng (if-elif-else):
#      - age < 6   -> ƯU TIÊN: Bệnh nhi, chuyển phòng khám Nhi
#      - age >= 80 -> ƯU TIÊN: Người cao tuổi, hỗ trợ xe lăn, phòng khám Lão khoa
#      - còn lại   -> KHÁM THƯỜNG: Lấy số thứ tự, chờ lượt
#   4. In phiếu khám bệnh điện tử
#
# TOÁN TỬ LOGIC SỬ DỤNG:
#   - Kiểm tra tên: dùng "not ... or ..." để bắt cả rỗng lẫn toàn khoảng trắng
#   - Kiểm tra tuổi ngoài phạm vi: dùng "or" (age < 0 OR age > 150)
#   - Phân luồng: if/elif/else với điều kiện số nguyên đơn giản

# Giới hạn tuổi hợp lý cho con người
AGE_MIN = 0
AGE_MAX = 150

# Ngưỡng phân luồng ưu tiên
CHILD_MAX  = 6    # Dưới 6 tuổi -> Bệnh nhi
ELDER_MIN  = 80   # Từ 80 tuổi -> Người cao tuổi


def validate_inputs(raw_name: str, raw_age: str) -> tuple:
    """
    Kiểm tra và làm sạch dữ liệu đầu vào.
    Trả về (full_name, age) nếu hợp lệ, hoặc raise ValueError nếu không.
    """

    # Bẫy 1: Tên rỗng hoặc chỉ toàn khoảng trắng
    full_name = raw_name.strip()
    if not full_name:
        raise ValueError("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

    # Bẫy 2a: Tuổi không phải số nguyên (âm dạng chuỗi, chữ cái, ký tự lạ)
    try:
        age = int(raw_age)
    except ValueError:
        raise ValueError("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

    # Bẫy 2b: Tuổi âm hoặc vô lý lớn
    if age < AGE_MIN or age > AGE_MAX:
        raise ValueError("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

    return full_name, age


def classify_patient(age: int) -> str:
    """
    Phân luồng bệnh nhân dựa trên tuổi.
    Điều kiện ưu tiên (trẻ em, người cao tuổi) kiểm tra trước.
    """

    if age < CHILD_MAX:
        return "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

    elif age >= ELDER_MIN:
        return "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

    else:
        # Trường hợp còn lại: từ 6 đến 79 tuổi
        return "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."


def print_medical_record(full_name: str, age: int, result: str):
    """In Phiếu khám bệnh điện tử tổng hợp."""
    print()
    print("=" * 55)
    print("       PHIẾU KHÁM BỆNH ĐIỆN TỬ")
    print("   Phòng khám Đa khoa 'Sức Khỏe Vàng'")
    print("=" * 55)
    print(f"  Họ và tên : {full_name}")
    print(f"  Tuổi      : {age}")
    print(f"  Phân luồng: {result}")
    print("=" * 55)
    print()


def run():
    print()
    print("==== HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN ====")
    print()
    raw_name = input("Họ và tên bệnh nhân : ")
    raw_age  = input("Tuổi bệnh nhân      : ")

    # Kiểm tra dữ liệu trước khi phân luồng
    # Nếu lỗi: in cảnh báo và kết thúc, không in phiếu
    try:
        full_name, age = validate_inputs(raw_name, raw_age)
    except ValueError as e:
        print()
        print(str(e))
        return

    result = classify_patient(age)
    print_medical_record(full_name, age, result)

if __name__ == "__main__":
    run()