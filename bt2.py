#Lỗi:
#Sử dụng toán tử OR ,chỉ cần một điều kiện đúng là cho phép hiến máu
#Ví dụ:tuổi < 18 nhưng cân nặng >= 50 vẫn được duyệt sai
#Đúng ra phải dùng AND => cả hai điều kiện đều phải đúng
#if donor_age >= 18 or donor_weight >= 50: lỗi logic
print("---- BLOOD DONOR SCREENING SYSTEM ----")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 or donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")

#code sửa:
print("---- BLOOD DONOR SCREENING SYSTEM ----")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ĐỦ ĐIỀU KIỆN. Vui lòng đến phòng hiến máu.")
else:
    print("Result: KHÔNG ĐỦ ĐIỀU KIỆN.")
    if donor_age < 18:
        print("- Lý do: Chưa đủ 18 tuổi.")
    if donor_weight < 50:
        print("- Lý do: Cân nặng dưới 50 kg.")
