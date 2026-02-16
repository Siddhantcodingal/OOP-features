class Employee:
    def __init__(self,name,ID,salary):
        self.name=name
        self.ID=ID
        self.salary=salary
    def show_details(self):
        print(f"name:{self.name}")
        print(f"ID:{self.ID}")
        print(f"salary:{self.salary} rupees")
class manager(Employee):
    def __init__(self,name,ID,salary,department):
        super().__init__(name,ID,salary)
        self.department=department
    def show_manager_details(self):
        super().show_details()
        print(f"department:{self.department}")
class developer(Employee):
    def __init__(self, name, ID, salary, department):
        super().__init__(name, ID, salary)
        self.department=department
    def show_developer_details(self):
        super().show_details()
        print(f"department:{self.department}")
m1=manager("John",1234,50000,"HR")
m1.show_manager_details()
d1=developer("Jack",4321,30000,"IT")
d1.show_developer_details()

