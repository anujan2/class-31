class IOString:
    def __init__(self):
        self.str1=''
    def getip(self):
            self.str1=input("Enter the word: ")
    def Output (self):
        print("Uppercase of the word: ",self.str1.upper())

obj=IOString()
obj.getip()
obj.Output()

