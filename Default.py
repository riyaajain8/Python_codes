def EmployeeInfo(Name, Age , Salary,City = "Pune"):
    print("Name:",Name)
    print("Age:",Age)
    print("Salary:",Salary)
    print("City:",City)

def main():
    EmployeeInfo(Age = 20,Name = "Riya",City = "Pune",Salary = 60000.5)     #CORRECT
    
if __name__ == "__main__":
    main()