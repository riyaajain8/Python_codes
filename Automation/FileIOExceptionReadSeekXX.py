#seek(Kuthe,kuthun)
#Kuthun : 0/ 1 / 2
# 0 : starting  (default nhi diya to)
# 1 : Current
# 2 : End

def main():
    fobj = None
    try:
        fobj = open("Hello.txt","r")                       
        print("File gets successfully opened")

        print("Current offset is:",fobj.tell())   #0

        fobj.seek(6,1)   #tu end se piche 6 steps aa
        print("Current offset is:",fobj.tell())   #11

        Data = fobj.read(6)   
        print("Current offset is:",fobj.tell())  #17

        print("Data from file is:",Data)              

        fobj.close()

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")

if __name__ == "__main__":
    main()
 