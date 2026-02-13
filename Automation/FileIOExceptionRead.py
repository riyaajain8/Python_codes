def main():
    fobj = None
    try:
        fobj = open("Hello.txt","r")                       
        print("File gets successfully opened")

        Data = fobj.read()    #data is array jisme data aayega  ...whole file read kr store kr data named string and then vo string read kro

        print("Data from file is:",Data)              

        fobj.close()

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")

if __name__ == "__main__":
    main()