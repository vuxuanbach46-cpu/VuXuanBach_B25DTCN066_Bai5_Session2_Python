try:
  full_name = input("Nhập họ và tên bệnh nhân: ").strip()

  if not full_name:
    print("Họ tên không được để trống.")
    exit()

  age = int(input("Nhập tuổi của bệnh nhân: "))
  if age <= 0 or age > 120:
    print("Tuổi không hợp lệ.")
    exit()

  spo2_level = int(input("Nhập mức oxy trong máu: "))
  if spo2_level < 0 or spo2_level > 100:
    print("Mức SpO2 phải nằm trong khoảng 0 - 100.")
    exit()

  heart_rate = int(input("Nhập nhịp tim (bpm): "))
  if heart_rate <= 0 or heart_rate > 250:
    print("Nhịp tim không hợp lệ.")
    exit()

  has_insurance = input("Có thẻ bảo hiểm y tế không (yes/no): ").strip().lower()
  if has_insurance != "yes" and has_insurance != "no":
    print("Lựa chọn bảo hiểm không hợp lệ.")
    exit()

except ValueError:
    print("Dữ liệu nhập phải là số nguyên hợp lệ.")
    exit()

print("--- PHIỂU KHÁM BỆNH ĐIỆN TỬ ---")

# quy tắc phân luông y khoa
if spo2_level < 90 or heart_rate > 120:
    print(f"Báo động đỏ : Cấp cứu khẩn cấp")
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    print(f"Báo động vàng : Cần theo dõi sát sao")
else:
    print(f"Báo động xanh : Tình trạng ổn định")


# Quy tắc tạm ứng viện phí
if age < 6 or age >= 80:
    print(
        f"{'Bệnh nhân' : <13} {full_name} được miễn tạm ứng viện phí do thuộc nhóm tuổi ưu tiên."
    )
elif has_insurance == "yes":
    print(f"{'Bệnh nhân' : <13}  {full_name} được giảm 50% : 250.000 đ.")
else:
    print(
        f"{'Bệnh nhân' : <13} {full_name} không thực đối tượng ưu tiên phải đóng 100% : 500.000 đ."
    )
