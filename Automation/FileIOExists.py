import os

def main():
    FileName = input("Enter the name of file:")    #user se liya hua naam

    Ret = os.path.exists(FileName)      #ret is boolean here will return either true olse false

    if (Ret == True):  
        fobj = open(FileName , "r")
        print("File gets succesfully opened")

    else:
        print("There is no such file")
    
if __name__ == "__main__":
    main()

#path : absolute(starts with /) and relative 2 types
#current directory nd parent directory : directory ke 2 type