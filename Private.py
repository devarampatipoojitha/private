class Employee:
    def __init__(self,name,age):
        self.name = name  # public attribute
        self._age = age # protected

    class subEmployee(Employee):
        def show_age{self):
            print("Age:",self._salary)

emp = Employee("Robert",60000)
print(emp.name)      # public accessible
emp.show_salary()    # Accessing private correctiy
# print(emp,_salary) #Error: Not accessible dirctly
