def main():
    try:
        open("Hello.txt","w")    #write mode
        print("File gets successfully opened")

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")

if __name__ == "__main__":
    main()

#pehlese file hogi to overwrite hojayega deta purana data protect nhi hosakta vo lost hoga