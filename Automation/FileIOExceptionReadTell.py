def main():
    fobj = None
    try:
        fobj = open("Hello.txt","r")                       
        print("File gets successfully opened")

        print("Current offset is:",fobj.tell())

        Data = fobj.read(6)   

        print("Current offset is:",fobj.tell())   #read krne ke baad offset aage badhega na

        print("Data from file is:",Data)              

        fobj.close()

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")

if __name__ == "__main__":
    main()

#offset is 