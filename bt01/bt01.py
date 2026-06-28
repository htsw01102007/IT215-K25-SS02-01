from fastapi import FastAPI # Import thư viện FastAPI để tạo ứng dụng Web API

app = FastAPI() # Khởi tạo một đối tượng (instance) ứng dụng FastAPI

# Tạo danh sách sinh viên bằng kiểu dữ liệu List gốc của Python
students = ["An", "Binh", "Cuong"]

# Khai báo một "Route" (đường dẫn API) với phương thức HTTP GET
# Đường dẫn được sửa thành "/students" để đồng bộ với yêu cầu của Frontend/Tester
@app.get("/students")
def get_students():
    """
    Hàm xử lý logic khi có yêu cầu gọi vào endpoint /students.
    Bản chất: Chúng ta trả về một Dictionary gốc của Python (gồm cặp Key-Value).
    FastAPI sẽ tự động convert Dictionary này thành định dạng JSON chuẩn.
    Tuyệt đối KHÔNG dùng hàm str(students) vì nó sẽ biến tất cả thành chuỗi chữ thô,
    khiến Frontend không thể đọc và phân tách dữ liệu dưới dạng mảng được.
    """
    return {
        "message": "Lay danh sach sinh vien thanh cong",
        "data": students  # Gửi trực tiếp list sinh viên cho Frontend
    }