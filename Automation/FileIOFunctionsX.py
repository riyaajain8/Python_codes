import os

def main():
    FileName = input("Enter the name of file:")   

    if(os.path.exists(FileName)):
        fobj = open(FileName,"w")
        
        #return value of each is boolean
        print(fobj.readable())      #read krnya krta open keli aahe ka
        print(fobj.writable())      #write mode hai ya nhi
        print(fobj.seekable())

    else:
        print("There is no such file")    

if __name__ == "__main__":
    main()

