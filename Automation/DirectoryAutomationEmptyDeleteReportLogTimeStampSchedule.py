import sys
import os
import time
import schedule

def DirectoryScanner(DirName = "Marvellous"):    #default arguments as marvellous
    Border = "-"*50
    timestamp = time.ctime()

    Logfilename = "Marvellous%s.log" %(timestamp)
    Logfilename = Logfilename.replace(" ","_")      #2 parameter chahiye replace ko (kisko krna , kisse krna)
    Logfilename = Logfilename.replace(":","_")

    fobj = open(Logfilename,"w")

    fobj.write(Border+"\n")
    fobj.write("this is a log file created by Marvellous Automation\n")
    fobj.write("This is a directory cleaner script\n")
    fobj.write(Border+"\n")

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

            if(os.path.getsize(fname) == 0):       #empty file
                EmptyFileCount = EmptyFileCount + 1
                os.remove(fname)                 # 0 byte wali files delete hojayegi
    
    fobj.write("Total files scanned:"+str(FileCount)+"\n")
    fobj.write("Total empty files found:"+str(EmptyFileCount)+"\n")
    fobj.write("This log file is created at:"+timestamp+"\n")       #+time.ctime() sirf essa likhsakte isse end time milega but iske iye dont create timestamp
    fobj.write(Border+"\n")

    fobj.close()

def main():

    Border = "-"*50
    print(Border)
    print("----------Marvellous Directory Automation---------")
    print(Border)

    if(len(sys.argv) != 2):
        print("Invalid number of arguments")
        print("please specify the name of directory")
        return                    #filter control starter ko jayega 

    # DirectoryScanner(sys.argv[1])
    schedule.every(1).minute.do(DirectoryScanner)

    while True:
        schedule.run_pending()      #pending work honge to do it
        time.sleep(1)

    print(Border)
    print("-Thank you for using Marvellous Directory Automation-")
    print(Border)

if __name__ == "__main__":
    main()