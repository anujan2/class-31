class Employement:
    def __init__(self):
        print('Employee created')
    def __del__(self):
        print("Destructor called")

def Create_obj():
    print('Making a object')
    obj=Employement()
    print('function end')
    return obj

print('Calling create_obj()function')
object=Create_obj()
print('Program END')
