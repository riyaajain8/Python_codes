def main():
    fobj = None
    try:
        fobj = open("Hello.txt","w")                        #write mode
        print("File gets successfully opened")

        fobj.write("Python Automation ")               #file me likho jay ganesh

        fobj.close()

    except FileNotFoundError:
        print("Unable to open file as there is no such file")

    finally:
        print("End of application")
        #fobj.close()    #scope problem hota if main me uper nhi bnaya uski uska resolution 4567 me hi rhega

if __name__ == "__main__":
    main()

#purana ke end me new data add hoga hence purana data protect hoke new add