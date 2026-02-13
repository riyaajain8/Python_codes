# Duck Typing : it is a concept where the type of an object is determined
# by its behaviouor(fun),not by its class

class InkjetPrinter:
    def printdocument(self , document):
        print("Inkjet printer printing :",document)

class LaserPrinter:
     def printdocument(self , document):
        print("Laser printer printing :",document)

class PdfWriter:
     def printdocument(self , document):
        print(f" Saving {document} as PDF")

#naked fun 0 indentation
def StartPrinting(Device):
    Device.printdocument("Marvellous Notes")

def main():
        StartPrinting(InkjetPrinter())
        StartPrinting(LaserPrinter())
        StartPrinting(PdfWriter())

main()


