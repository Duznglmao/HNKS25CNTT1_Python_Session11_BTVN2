"""
employee gồm các key: employee_id, full_name, department, status
employee[0] gây lỗi vì dictionary truy cập bằng key, không phải index
Dictionary không truy cập phần tử bằng index như list
Để lấy mã nhân viên: employee["employee_id"]
employee["name"] gây lỗi vì key name không tồn tại, chỉ có full_name thôi
key đúng là full_name
employee["employee_status"] = "official" sẽ tạo key mới chứ không cập nhật key cũ
Muốn cập nhật trạng thái phải dùng key status
employee.append() gây lỗi vì dictionary không có phương thức đó
Thêm lương cơ bản: employee["base_salary"] = 15000000
del employee["team"] gây lỗi vì key team không tồn tại
Muốn xóa phòng ban dùng key department
"""

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)