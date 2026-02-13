import os

def main():
    FileName = input("Enter the name of file:")   

    if(os.path.exists(FileName)):    #exists true bola to hi enter hoga isme

        Ret = os.path.isabs(FileName)

        if(Ret ==True):
            print("It is absolute path")

        else:
            print("It is relative path")

            #relative path ko absolute path me using New Path named string
            NewPath = os.path.abspath(FileName)  
            print("Updated path:",NewPath)  

    else:
        print("There is no such file")

if __name__ == "__main__":
    main()
