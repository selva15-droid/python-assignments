class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Overloading ==
    def __eq__(self, other):
        return self.marks == other.marks

    # Overloading >
    def __gt_
    _(self, other):
        return self.marks > other.marks


# Usage
s1 = Student("Alice", 85)
s2 = Student("Bob", 90)

print(s1 == s2)   # False
print(s1 > s2)    # False
print(s2 > s1)    # True
class CreditCard:
    def process_payment(self):
        print("Processing payment using Credit Card")


class PayPal:
    def process_payment(self):
        print("Processing payment using PayPal")


class Bitcoin:
    def process_payment(self):
        print("Processing payment using Bitcoin")
def process_order(payment_method):
    payment_method.process_payment()
process_order(CreditCard())
process_order(PayPal())
process_order(Bitcoin())
