""". Phân tích & Đề xuất giải pháp
Phân tích Input/Output
Dữ liệu đầu vào (Input):

patient_age (Tuổi): Kiểu số nguyên. Yêu cầu: < 75.

systolic_bp (Huyết áp tâm thu): Kiểu số nguyên. Yêu cầu: 90 <= Huyết áp <= 140.

blood_sugar (Đường huyết): Kiểu số nguyên. Yêu cầu: < 150.

Dữ liệu đầu ra (Output):

Nếu dữ liệu chứa số âm hoặc ký tự rác: In ra chuỗi cảnh báo "Dữ liệu nhập vào không hợp lệ".

Nếu thỏa mãn tất cả: In ra "ĐỦ ĐIỀU KIỆN PHẪU THUẬT".

Nếu trượt bất kỳ tiêu chí y khoa nào: In ra "TỪ CHỐI PHẪU THUẬT" kèm theo lý do chi tiết.

Đề xuất 2 giải pháp
Giải pháp 1: Gộp điều kiện (Flat Logic): Dùng toán tử logic and để gộp tất cả điều kiện y khoa vào một dòng if duy nhất. Nếu đúng thì cho phép phẫu thuật, nếu sai thì chuyển sang else để từ chối.

Giải pháp 2: Điều kiện lồng nhau (Nested If): Đưa từng chỉ số qua các lớp kiểm tra (Tuổi -> Huyết áp -> Đường huyết). Nếu qua được lớp này mới cho vào lớp tiếp theo. Nếu trượt ở lớp nào thì bung thông báo lỗi cụ thể của lớp đó"""
#Code:
age_input = input("Nhập tuổi bệnh nhân: ").strip()
bp_input = input("Nhập chỉ số huyết áp tâm thu (mmHg): ").strip()
sugar_input = input("Nhập chỉ số đường huyết (mg/dL): ").strip()

is_valid = True

if not (age_input.isdigit() or (age_input.startswith('-') and age_input[1:].isdigit())):
    is_valid = False
elif not (bp_input.isdigit() or (bp_input.startswith('-') and bp_input[1:].isdigit())):
    is_valid = False
elif not (sugar_input.isdigit() or (sugar_input.startswith('-') and sugar_input[1:].isdigit())):
    is_valid = False

if not is_valid:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    patient_age = int(age_input)
    systolic_bp = int(bp_input)
    blood_sugar = int(sugar_input)

    if patient_age < 0 or systolic_bp < 0 or blood_sugar < 0:
        print("Dữ liệu nhập vào không hợp lệ")
    else:
        if patient_age < 75:
            if 90 <= systolic_bp <= 140:
                if blood_sugar < 150:
                    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
                else:
                    print("TỪ CHỐI PHẪU THUẬT (Lý do: Đường huyết vượt mức an toàn 150 mg/dL)")
            else:
                print("TỪ CHỐI PHẪU THUẬT (Lý do: Huyết áp tâm thu ngoài giới hạn an toàn 90-140 mmHg)")
        else:
            print("TỪ CHỐI PHẪU THUẬT (Lý do: Tuổi bệnh nhân vượt quá giới hạn an toàn)")