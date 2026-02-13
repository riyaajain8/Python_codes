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

    FileCount = 0           #0 se vo int hojayenge
    EmptyFileCount = 0

    for FolderName,SubFolder,FileName in os.walk(DirName):

        for fname in FileName:
            FileCount = FileCount + 1

            fname = os.path.join(FolderName,fname)
            print ("Filename :",fname)
            print("File Size:",os.path.getsize(fname))

            if(os.path.getsize(fname) == 0):       #empty file
                EmptyFileCount = EmptyFileCount + 1
                os.remove(fname)                 # 0 byte wali files delete hojayegi
    
    Border = "-"*50
    print(Border)
    print("--------------Automation Report-------------------")
    print("Total files scanned:",FileCount)
    print("Total empty files found:",EmptyFileCount)
    print(Border)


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

    print(Border)
    print("-Thank you for using Marvellous Directory Automation-")
    print(Border)

if __name__ == "__main__":
    main()