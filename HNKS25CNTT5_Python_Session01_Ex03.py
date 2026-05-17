name_patient = input('Mời bạn nhập họ và tên bệnh nhân: ');
medical = int(input('Mời bạn nhập mã bệnh án: '));
clinic = input('Mời bạn nhập Khoa/Phòng khám: ');

medical_code = "BA" + str(medical);

print(f"Bệnh Nhân: {name_patient} - Mã BA: {medical_code} - Chuyển tới: {clinic}");