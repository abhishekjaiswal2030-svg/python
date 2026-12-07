class DMart:
    def __init__(self, id, name, amount):
        self.id = id
        self.name = name
        self.amount = amount

    def discount(self, total):
        if total > 500:
            final = total - total * 20 / 100
            print(final)
        elif total > 250:
            final = total - total * 10/ 100
            print(final)
        elif total > 100:
            final = total - total * 5 / 100
            print(final)
        else:
            print("No discount")
            return total
        
user = DMart(101, "abhishek", 10000)
user.discount(500)










# self.u_input_1=int(input())
#             self.u_input_2=int(input())
#             self.u_input_3=int(input())
#             self.u_input_4=int(input())
