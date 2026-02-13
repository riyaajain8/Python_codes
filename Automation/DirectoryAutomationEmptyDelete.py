import sys
import os

def DirectoryScanner(DirName = "Marvellous"):    #default arguments as marvellous
    Ret = False     #taki Ret boolean bnjaye 

    Ret = os.path.exists(DirName)
    if(Ret == False):
        print("There is no such directory")
        return           #main kadhe janar

    Ret = os.path.isdir(DirName)    #directory aahe ka even if exist krte
    if(Ret == False):
        print("It is not a directory")
        return

    for FolderName,SubFolder,FileName in os.walk(DirName):
        for fname in FileName:
            fname = os.path.join(FolderName,fname)
            print ("Filename :",fname)
            print("File Size:",os.path.getsize(fname))

            if(os.path.getsize(fname) == 0):       #empty file
                os.remove(fname)                 # 0 byte wali files delete hojayegi

def main():

    Border = "-"*50
    print(Border)
    print("----------Marvellous Directory Automation---------")
    print(Border)

    if(len(sys.argv) != 2):
        print("Invalid number of arguments")
        print("please specify the name of directory")
        return                    #filter control starter ko jayega 

    DirectoryScanner(sys.argv[1])

if __name__ == "__main__":
    main()