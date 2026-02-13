def main():
    fobj = None
    try:
        fobj = open("Hello.txt","r")                       
        print("File gets successfully opened")

        Data = fobj.read(6)     #ab parameter diya to whole file mnhi read hogi only pehle 6 bytes read honge    

        print("Data from file is:",Data)              

        fobj.close()

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")

if __name__ == "__main__":
    main()

#read me parameters ke options ai
#parameter diya nhi to wholw file
#parameter diya to only utne bytes