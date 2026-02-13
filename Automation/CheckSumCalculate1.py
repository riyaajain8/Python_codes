import hashlib      #os dependent module

def CalculateCheckSum(FileName):
    fobj = open(FileName, "rb")

    hobj = hashlib.md5()    #md5 class ka obj hobj

    Buffer = fobj.read(1000)    #1024 byte read kr.. jisme data aane wala hai usko buffer naam diya

    while(len(Buffer)>0):
        hobj.update(Buffer)
        Buffer = fobj.read(1000)

    fobj.close()

    return hobj.hexdigest()

def main():
    Ret = CalculateCheckSum("Demo.txt")

    print("Checksum is:",Ret)

if __name__ == "__main__":
    main()