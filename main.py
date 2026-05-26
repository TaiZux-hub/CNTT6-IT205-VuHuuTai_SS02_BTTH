print('--- NHẬP THÔNG TIN BỆNH NHÂN ---')

patient_name = input("Nhập tên bệnh nhân: ");
birth_year = int(input("Nhập năm sinh: "));
sick_days = int(input("Nhập số ngày bị bệnh: "));
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "));
medical_fee = float(input("Nhập chi phí khám: "));

current_year = 2026;

if patient_name == "":
    print("LỖI: Tên bệnh nhân không được để trống.");

elif birth_year < 1900 or birth_year > current_year:
    print("LỖI: Năm sinh không hợp lệ.");

elif sick_days < 0:
    print("LỖI: Số ngày bị bệnh không hợp lệ.");

elif body_temperature < 30 or body_temperature > 45:
    print("LỖI: Nhiệt độ cơ thể không hợp lệ.");

elif medical_fee <= 0:
    print("LỖI: Chi phí khám phải lớn hơn 0.");


else:

    patient_age = current_year - birth_year

    extra_fee = medical_fee * 0.10
    total_fee = medical_fee + extra_fee


    if body_temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm";
    elif body_temperature > 38:
        health_status = "Sốt cao";
    elif body_temperature > 37.5:
        health_status = "Sốt nhẹ";
    else:
        health_status = "Bình thường";


    if health_status == "Nguy hiểm":
        if patient_age > 60:
            priority_level = "Cấp cứu";
        else:
            priority_level = "Ưu tiên cao";
    else:
        priority_level = "Bình thường";

    fee_level = "Cao" if total_fee > 500000 else "Thấp"

    print("--- KẾT QUẢ ---")

    print("Tên:", patient_name)
    print("Tuổi:", patient_age)
    print("Nhiệt độ:", body_temperature, "°C")
    print("Số ngày bệnh:", sick_days)

    print("\nTình trạng:", health_status)
    print("Mức độ ưu tiên:", priority_level)

    print("\nTổng chi phí:", total_fee, "VND")
    print("Mức chi phí:", fee_level)