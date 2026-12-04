class Employee:
    def __init__(self, employee_id, name, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.employee_id = employee_id
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        # 1. Accepts new_salary, 2. Checks if negative
        if new_salary < 0:
            # 3. Raises ValueError if negative
            raise ValueError("Salary cannot be negative")
        # 4. Otherwise, updates the private __salary attribute
        self.__salary = new_salary

    def display_info(self):
        return f"Name: {self.name}, Employee_id: {self.employee_id}, Salary: {self.__salary}"

    def calculate_bonus(self):
        return self.__salary * 0.05



