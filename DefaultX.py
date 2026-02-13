def EmployeeInfo(Name, Age , Salary,City = "Pune"):
    print("Name:",Name)
    print("Age:",Age)
    print("Salary:",Salary)
    print("City:",City)

def main():
    EmployeeInfo("Riya",20,60000.5,"Mumbai")    
    
if __name__ == "__main__":
    main()