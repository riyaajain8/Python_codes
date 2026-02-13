def EmployeeInfo(Name, Age , Salary,City):
    print("Name:",Name)
    print("Age:",Age)
    print("Salary:",Salary)
    print("City:",City)

def main():
    #EmployeeInfo("Riya",20,60000.50,"Pune")     #CORRECT
    #EmployeeInfo(20,"Riya","Pune",60000.50)     #WRONG
    
    #KEYWORD ARGUMENT
    EmployeeInfo(Age = 20,Name = "Riya",City = "Pune",Salary = 60000.5)     #CORRECT
    
if __name__ == "__main__":
    main()