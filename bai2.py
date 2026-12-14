class Task:
    def __init__(self, id, name, employess):
        self.id = id
        self.name = name
        self.employess = employess

class Queue:
    def __init__(self):
        self.items = []

    def enqueu(self, data):
        self.items.append(data)

    def display(self):
        if not len(self.items):
            print("Danh sách trống")
            return None
        for i in self.items:
            print(f"ID: {i.id} | Tên: {i.name} | Người thực hiện: {i.employess}")

def menu():
    return input("""
--------------- QUẢN LÝ CÔNG VIỆC -----------------
1.	Thêm mới 1 tiến trình công việc (enqueu)
2.	Hiển thị tất cả tiến trình công việc 
3.	Hiển thị tiến trình công việc đầu tiên (dequeue)
4.	Cập nhật thông tin tiến trình công việc
5.	Thoát.
    Hãy nhập lựa chọn của bạn: """).strip()

def main():
    items = Queue()
    while True:
        match menu():
            case "1":
                id = input("Hãy nhập ID: ").strip()
                name = input("Hãy nhập tên việc: ").strip()
                employess = input("Hãy nhập tên người thực hiện: ").strip()
                new_task = Task(id=id, name=name, employess=employess)
                items.enqueu(new_task)
                print("Thêm thành công")

            case "2":
                items.display()
            case _:
                print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()