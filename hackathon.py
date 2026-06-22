class CourseRegistration:
    def __init__(self, id, student_name , course_name , tuition_fee , discount , extra_fee ):
        self.id = id
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee  = 0
        self.fee_type  = ""
    def calculate_total_fee(self):
        self.setotal_fee = (self.tuition_fee - self.discount ) + self.extra_fee
    def classify_fee(self):
        if self.total_fee < 3000000:
            self.fee_type = "Thấp"
        elif self.total_fee < 7000000:
            self.fee_type = "Trung bình"
        elif self.total_fee < 15000000:
            self.fee_type = "Cao"
        else:
          print('Rất cao')  
        
class CourseRegistrationManager:
    def __init__(self):
        self.registrations = []
    
    def add_registration(self):
        id = input('Mời nhập mã đăng ký: ')
        student_name = input('Họ tên học viên: ')
        course_name = input('Tên khóa học: ')
        tuition_fee = float(input('Học phí gốc: '))
        discount = float(input('giảm giá: '))
        extra_fee = float(input('Phụ phí: '))
        new_coursere = CourseRegistration(id , student_name, course_name, tuition_fee, discount, extra_fee)
        new_coursere.calculate_total_fee()
        new_coursere.classify_fee()
        self.registrations.append(new_coursere)
    
    def show_all(self):
        if not self.registrations:
            print('Danh sách đăng ký khóa học đang rỗng!')
            return
        print('===DANH SÁCH ĐĂNG KÝ KHÓA HỌC===')
        print(f"{'Mã đăng ký':<7} | {'Họ tên học viên':<15} | {'Tên khóa học':<15} | {'Học phí gốc':<12} | {'Giảm giá':<12} | {'Phụ phí':<10} | {'Tổng học phí':<15} | {'Phân loại học phí':<10} |")
        print('==============================================================================================================================')
        for r in self.registrations:
            print(f"{r.id:<9} | {r.student_name:<17} | {r.course_name:<17} | {r.tuition_fee:<12} | {r.discount:<12} | {r.extra_fee:<10} | {r.total_fee:<15} | {r.fee_type:<10} |")
            print('==========================================================================================================================')
    def update_registration(self):
        update_id = input('Nhập mã cần cập nhật: ')
        for r in self.registrations:
            if r.id == update_id:
                r.tuition_fee = float(input('Học phí gốc mới: '))
                r.discount = float(input('Nhập giảm giám  học phí mới: '))
                r.extra_fee = float(input('Nhập phụ phí học phí mới: '))
                r.calculate_total_fee()
                r.classify_fee()
                return
        print('Không tìm thấy đăng ký khóa học cần cập nhật')
    def delete_registration(self):      
        delete_id = input('Nhập mã đăng ký cần xóa : ')
        for r in self.registrations:
            if r.id == delete_id:
                confirm = input("Bạn có chắc muốn xóa đăng ký khóa học này không? (Y/N): ")
                if confirm == "Y":
                    self.registrations.remove(r)
                    print('Xóa đăng ký khóa học thành công!')
                elif confirm == "N":
                    print('hủy thao tác')
                else:
                    print('thông báo lựa chọn không hợp lệ')       
        print('Không tìm thấy đăng ký khóa học cần cập nhật')
    
    def search_registration(self):
        search_name = input('Nhập tên đơn hàng cần tìm: ')
        search_result =[]
        for r in self.registrations:
            if search_name in r.course_name or search_name in r.student_name:
                search_result.append(r)
            if len(search_result) == 0:
                print(' Không tìm thấy đăng ký khóa học phù hợp!')
                return
        print(f"{'Mã đăng ký':<7} | {'Họ tên học viên':<15} | {'Tên khóa học':<15} | {'Học phí gốc':<12} | {'Giảm giá':<12} | {'Phụ phí':<10} | {'Tổng học phí':<15} | {'Phân loại học phí':<10} |")
        print('==============================================================================================================================')
        for r in search_result:
            print(f"{r.id:<9} | {r.student_name:<17} | {r.course_name:<17} | {r.tuition_fee:<12} | {r.discount:<12} | {r.extra_fee:<10} | {r.total_fee:<15} | {r.fee_type:<10} |")
            print('==========================================================================================================================')
        
        
    
manager = CourseRegistrationManager()
def main():
    while True:
        print('''
================ MENU ================
1. Hiển thị danh sách đăng ký khóa học
2. Thêm đăng ký khóa học mới
3. Cập nhật học phí
4. Xóa đăng ký khóa học
5. Tìm kiếm đăng ký
6. Thoát
=====================================
Nhập lựa chọn của bạn:

          ''')
        choice = input('Mời bạn nhập lựa chọn: ')
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_registration()
            case '3':
                manager.update_registration()
            case '4':
                manager.delete_registration()
            case '5':
                manager.search_registration()
            case '6':
                print('Thoát')
                break
            case _:
                print('LỖI: vui lòng nhập lại')
if __name__ == "__main__":
    main()