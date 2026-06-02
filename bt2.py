# code đề bài
""" # Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points) """

# Theo code đề bài, đây là các câu trả lời các vấn đề bên trong nó:
""" 
1. Đây là biến toàn cục (Global Variable) vì nó được khai báo bên ngoài tất cả các hàm và có thể được truy cập từ nhiều nơi trong chương trình.

2. Vì sao xuất hiện lỗi UnboundLocalError?

Trong hàm:

def add_reward_points(points_earned):
    total_points = total_points + points_earned

Python thấy có phép gán:
total_points = ... nên mặc định hiểu rằng total_points là biến cục bộ (local variable) của hàm.

Khi thực hiện vế phải: total_points + points_earned

Python cố đọc giá trị của biến cục bộ total_points, nhưng biến này chưa được gán giá trị nào trước đó.

Vì vậy xuất hiện lỗi:

UnboundLocalError: local variable 'total_points' referenced before assignment
#Nếu chỉ đọc (print) thì có lỗi không?** Nếu bạn chỉ dùng lệnh `print(total_points)` bên trong hàm mà **không** có bất kỳ phép gán (`=`) nào tác động lên nó, chương trình sẽ **không bị lỗi**. Python sẽ tìm biến trong phạm vi cục bộ, khi không thấy, nó sẽ tự động tìm lên phạm vi toàn cục và in ra giá trị `100`.

4. Cách sửa 1: Dùng từ khóa nào?
Sử dụng từ khóa: global
Dòng: global total_points nói với Python rằng dùng biến toàn cục total_points, không tạo biến cục bộ mới.

5. Cách sửa 2 (Ưu tiên - Clean Code)
Một hàm tốt nên nhận dữ liệu đầu vào qua tham số, để xử lý nó thì chúng ta dùng return để trả kết quả.

"""
# code sửa

total_points = 100


def add_reward_points(current_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
    return current_points + points_earned


total_points = add_reward_points(total_points, 50)

print("Tổng điểm hiện tại của khách hàng:", total_points)