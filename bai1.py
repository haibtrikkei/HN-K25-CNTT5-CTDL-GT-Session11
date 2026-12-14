class Job:
    def __init__(self, job_id, job_name, date, status):
        self.job_id = job_id
        self.job_name = job_name
        self.date = date
        self.status = status

    def __str__(self):
        return(f"Id: {self.job_id} | Name: {self.job_name} | Date: {self.date} | Status: {self.status}")

class Stack:
    def __init__(self):
        self.data = []
    #push 
    def push(self, job):
        self.data.append(job)
    # pop
    def pop(self):
        if self.data:
            return self.data.pop()
        return None
    # peek
    def peek(self):
        if self.data:
            return self.data[-1]
        return None

    def view(self): # 2
        if self.data is None:
            print("Danh sách rỗng")
            return
        print("\nDANH SÁCH CÔNG VIỆC:")
        for cv in range(len(self.data) -1, -1, -1):
            print(self.data[cv])

    def find_id(self, job_id): #3
        if not self.data:
            print("Danh sách rỗng")
            return None

        for i in range(len(self.data) - 1, -1, -1):
            if self.data[i].job_id == job_id:
                return self.data[i]

        return None

    def find_name(self, job_name): #4
        if not self.data:
            print("Danh sách rỗng")
            return None

        for i in range(len(self.data) - 1, -1, -1):
            if self.data[i].job_name == job_name:
                return self.data[i]

    def update_job(self, job_id): #5
        if not self.data:
            print("Danh sách rỗng")
            return None

        for i in range(len(self.data) - 1, -1, -1):
            if self.data[i].job_id == job_id:
                job = self.data[i]
                print(f"\nThông tin hiện tại: {job}")
                print("(Nhấn Enter nếu muốn giữ nguyên thông tin cũ)")

                new_name = input("Nhập tên công việc mới: ").strip()
                new_date = input("Nhập ngày thực hiện mới: ").strip()
                new_status = input("Nhập trạng thái mới: ").strip()

                if new_name:
                    job.job_name = new_name
                if new_date:
                    job.date = new_date
                if new_status:
                    job.status = new_status
                return True
        return False



choice = "0"
job_list = Stack()

while choice <"6":
    print("--------------- QUẢN LÝ CÔNG VIỆC -----------------\n")
    print("1.   Thêm mới 1 công việc\n")
    print("2.   Hiển thị tất cả công việc\n")
    print("3.   Tìm kiếm công việc theo mã công việc\n")
    print("4.   Tìm kiếm công việc theo tên công việc\n")
    print("5.   Cập nhật thông tin công việc\n")
    print("6.   Thoát.\n")
    choice = input("Nhập lựa chọn của bạn: ")
    if choice == "1":
        job_id = input("Nhập mã công việc mới: ")
        name = input("Nhập tên công việc: ")
        date = input("Nhập ngày thực hiện: ")
        status = input("Nhập trạng thái: ")
        job = Job(job_id, name, date, status)
        job_list.push(job)
        print("Đã thêm thành công")
    elif choice=="2":
        job_list.view()
    elif choice == "3":
        ma_cv = input("nhập mã công việc cần tìm: ").strip()
        ket_qua = job_list.find_id(ma_cv)
        if ket_qua:
            print("Tìm thấy công việc")
            print(ket_qua)
        else:
            print(f"không tìm thấy công việc có mã : {ma_cv}")
    elif choice == "4":
        ten_cv = input("nhập tên công việc cần tìm: ").strip()
        ket_qua = job_list.find_name(ma_cv)
        if ket_qua:
            print("Tìm thấy công việc")
            print(ket_qua)
        else:
            print(f"không tìm thấy công việc có tên : {ten_cv}")
    elif choice == "5":
        job_id = input("Nhập mã CV cần cập nhật").strip()
        if job_list.update_job(ma_cv):
            print("Cập nhật công việc thành công!")
        else:
            print(f"Không tìm thấy công việc có mã '{ma_cv}'.")

    elif choice =="6":
        print("Thoát chương trình")
        break