print('#single Inhertance')
class vehicle:
    def info(self):
        print('This is a vechile')
class car(vehicle):
    def carinfo(self):
        print('This is a car')
obj1 = car()
obj1.carinfo()
obj1.info()

print('#2.Multiple Inhertance')
class father:
    def father_info(self):
        print('This is a father')

class mother:
    def mother_info(self):
        print('This is a mother')
        

class child(father,mother):
    def child_info(self):
        print('This is a child')

obj1 = child()
obj1.child_info()
obj1.father_info()
obj1.mother_info()

print('#Multilevel Inhertance')
class person:
    def get_name(self):
        print('selva')
class employee(person):
    def get_employee_id(self):
        print('4005')
class manager(employee):
    def get_department(self):
        print('Python')

obj1 = manager()
obj1.get_name()
obj1.get_employee_id()
obj1.get_department()

print('#4.Hyrorical Inhertance')
class animal:
    def animal_sound(self):
        print('Animals make sounds.')

class dog(animal):
    def bark(self):
        print('Dog barks')

class cat(animal):
    def meow(self):
        print('Cat meows')

obj1 = dog()
obj2 = cat()
obj1.bark()
obj2.meow()

print('#5.hybrid Inhertace')
class device:
    def power_on(self):
        print('device power on')

class phone(device):
    def  make_call (self):
        print('Making call')

class tablet(device):
    def apple(self):
        print('browsing a web')
class smart:
    def connect_to_wifi(self):
        print('connected to wifi')


obj1 = phone()
obj1.power_on()
obj1.make_call()















        

































        









        
