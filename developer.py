from employee import Employee

class Developer(Employee):
    def __init__(self, employee_id, name, salary, programming_language):
        self.programming_language = programming_language
        super().__init__(employee_id, name, salary)

    def calculate_bonus(self):
        return self.get_salary() * 0.1
    def display_info(self):
        Developer_info = super().display_info()
        return f"{Developer_info}, Programming Language: {self.programming_language}"

