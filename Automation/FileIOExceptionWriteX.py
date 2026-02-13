def main():
    fobj = None
    try:
        fobj = open("Hello.txt","w")                        #write mode
        print("File gets successfully opened")

        fobj.write("Jay Ganesh... Marvellous")               #file me likho jay ganesh

        fobj.close()

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")
        #fobj.close()    #scope problem hota if main me uper nhi bnaya uski uska resolution 4567 me hi rhega

if __name__ == "__main__":
    main()