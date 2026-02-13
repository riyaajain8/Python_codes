import os

def main():
    FileName = input("Enter the name of file:")   

    Ret = os.path.isabs(FileName)

    if(Ret ==True):
        print("It is absolute path")

    else:
        print("It is relative path")

        #relative path ko absolute path me using New Path named string
        NewPath = os.path.abspath(FileName)  
        print("Updated path:",NewPath)  

if __name__ == "__main__":
    main()

#isme issue hai blind method ka even if file exist nhi krti to bhi absolute path dedegi