def EmployeeInfo(Name, Age , Salary,City):
    print("Name:",Name)
    print("Age:",Age)
    print("Salary:",Salary)
    print("City:",City)

def main():
    #KEYWORD ARGUMENT
    EmployeeInfo(Age = 20,Name = "Riya",City = "Pune",Salary = None)     #CORRECT
    
if __name__ == "__main__":
    main()