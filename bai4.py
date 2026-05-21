# Nếu có từ 20 học viên đi học trở lên → lớp học ổn định
# Nếu có dưới 20 học viên đi học → lớp cần được nhắc nhở theo dõi
# Nếu có 0 học viên đi học → lớp vắng toàn bộ, bỏ qua đánh giá trạng thái

#  chi nhánh ->2: lớp ->n: học viên

# Mỗi lớp : nhập , xử lý , in trạng thái

number_branches = int(input('Nhập số lượng chi nhánh: '))

for i in range(1,number_branches + 1) :
  print(f'---- CHI NHÁNH {i} ----')
  for j in range(1,3) :
    
    number_student = int(input(f'Nhập số học viên đi học của lớp {j}: '))
    
    if number_student < 0 :
      while number_student < 0 :
        print('Số học viên không hợp lệ !!')
        number_student = int(input(f'Nhập số học viên đi học của lớp {j}: '))
        
    if number_student == 0 :
      print('Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.')
      continue
    
    # xử lý đánh giá
    evaluation = ''
    if number_student > 20 :
      evaluation = 'Lớp học ổn định'
    else :
      evaluation = 'Lớp cần đc nhắc nhở theo dõi'
    
    print(f'Chi nhánh {i} - Lớp {j}: {evaluation}')
    

# input : số lượng chi nhánh , số học viên của từng lớp
# output : danh sách lớp học theo chi nhánh và đánh giá lớp học

# Giải pháp : sử dụng vòng lặp for để nhập thông tin số chi nhanh chính xác
# sử dụng while để check thông tin input số lượng học viên bao h đúng với đi tiếp
# xử lý logic đánh giá