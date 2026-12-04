from employee import Employee

class Manager(Employee):
    def __init__(self, employee_id, name, salary, department):
        super().__init__(employee_id, name, salary)
        self.department = department

    def calculate_bonus(self):
        return self.get_salary() * 0.15
    def display_info(self):

        base_info = super().display_info()
        return f"{base_info}, Department: {self.department}"


from manager import Manager

manager1 = Manager("MGR001", "Ahmad", 200000, "IT")

print(manager1.display_info())
print(manager1.calculate_bonus())