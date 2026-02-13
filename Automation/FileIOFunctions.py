import os

def main():
    FileName = input("Enter the name of file:")   

    if(os.path.exists(FileName)):
        fobj = open(FileName,"r")

        print(fobj.name)    #name of file milega
        print(fobj.mode)    #mode r/w/a/
        print(fobj.closed)   #close zhali ki nahi

        fobj.close()
        print(fobj.closed)

    else:
        print("There is no such file")    

if __name__ == "__main__":
    main()

