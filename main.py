import datetime

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    
    # Khởi tạo các biến đếm
    tre_em = 0
    truong_thanh = 0
    nguoi_cao_tuoi = 0
    
    # Lấy năm hiện tại từ hệ thống để tính tuổi chính xác
    current_year = datetime.datetime.now().year
    
    # Duyệt qua từng hồ sơ trong danh sách
    for record in records:
        # Tách chuỗi bằng ký tự '-' để lấy các thành phần
        # Ví dụ: "BN001-Nguyen Van A-1985-Viem Phoi" -> ['BN001', 'Nguyen Van A', '1985', 'Viem Phoi']
        info = record.split('-')
        
        # Lấy năm sinh ở vị trí index 2 và ép sang kiểu số nguyên
        birth_year = int(info[2])
        
        # Tính tuổi
        age = current_year - birth_year
        
        # Phân loại và cộng dồn vào biến đếm
        if age < 16:
            tre_em += 1
        elif 16 <= age <= 60:
            truong_thanh += 1
        else:
            nguoi_cao_tuoi += 1
            
    # In kết quả thống kê ra màn hình
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {nguoi_cao_tuoi} bệnh nhân")
    print("--------------------------------------")