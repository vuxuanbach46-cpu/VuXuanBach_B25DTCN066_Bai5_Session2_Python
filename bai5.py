try:
  full_name = input('Nhập họ và tên bệnh nhân: ')
  age = int(input('Nhập tuổi của bệnh nhân: '))
  spo2_level = int(input('Nhập mức oxy trong máu: '))
  heart_rate = int(input('Nhập nhịp tim (bpm): '))
  has_insurance = input('Có thẻ bảo hiểm y tế không (yes/no): ').strip().lower()
except ValueError:
  print('Dữ liệu nhập không hợp lệ. Vui lòng kiểm tra lại.')
  exit()

if has_insurance != 'yes' and has_insurance != 'no':
  print('Lựa chọn bảo hiểm không hợp lệ. Vui lòng nhập "yes" hoặc "no".')
  exit()

print('--- PHIỂU KHÁM BỆNH ĐIỆN TỬ ---') 

# quy tắc phân luông y khoa
if spo2_level < (spo2_level * 0.9) or heart_rate > 120:
  print(f'Báo động đỏ : Cấp cứu khẩn cấp')
elif spo2_level < (spo2_level * 0.95) or heart_rate > 100:
  print(f'Báo động vàng : Cần theo dõi sát sao')
else:
  print(f'Báo động xanh : Tình trạng ổn định')


# Quy tắc tạm ứng viện phí
if age < 6 or age >=80:
  print(f'{'Bệnh nhân' : <13} {full_name} được miễn tạm ứng viện phí do thuộc nhóm tuổi ưu tiên.')
elif has_insurance == 'yes':
  print(f'{'Bệnh nhân' : <13}  {full_name} được giảm 50% : 250.000 đ.')
else:
  print(f'{'Bệnh nhân' : <13} {full_name} không thực đối tượng ưu tiên phải đóng 100% : 500.000 đ.') 
