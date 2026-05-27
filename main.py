# create class
class IOString:
# constructor to set default value
    def __init__(self):
        self.str1 = ""

# function to get input from user 
    def get_string(self):
        self.str1 = input("Enter a string: ")     

# function to print in upper case
    def print_string(self):
        res = self.str1.upper()
        print("After capitalizing the string: ", res)          

# create object of class
obj = IOString()
obj.get_string()
obj.print_string()  