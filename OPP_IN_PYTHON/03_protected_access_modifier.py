# illustrating protected members and protected access modifiers 
# Parent class
class details:
    _name = "vaishnavi"
    _age = 21
    _job = "student"


# Child class
class pro_mod(details):

    def __init__(self):
        print(self._name)
        print(self._age)
        print(self._job)

    # Getter method for name
    def get_name(self):
        return self._name

    # Getter method for age
    def get_age(self):
        return self._age


# Create object
obj = pro_mod()

# Access protected members using methods
print("Name:", obj.get_name())
print("Age:", obj.get_age())