# class Canteen:
#     def __init__(self,name,quantity,price):
#         self.name=name
#         self.quantity=quantity
#         self.price=price
# class details(Canteen):
#     def __init__(self, name, quantity, price):
#         super().__init__(name, quantity, price)
#     def display_details(self):

   

        
    #     self.item1=item1
    #     print("you purchased item1",self.name)
    # def display_quantity(self):
    #     print("you purchased item2",self.name,self.quantity,self.price)
    # def display_price(self):
    #     print("you purchased item3",self.name,self.quantity,self.price)


# SECTION-1
print("the total taxi fare :")
price=int(input("enter the totall taxi fare"))
print("the num persons")
num=int(input("enter the num of persond"))
ammount=price/num
print("the amount each person should pay:",ammount)


# SECTION-5
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def display_details(self):
        print("book",self.title,self.author)
        
# a=obj()


# class Food_order():
#     def __init__(self,customer_name,food_item,quantity,price):
#         self.customer_name=customer_name
#         self.food_item=food_item
#         self.quantity=quantity
#         self.price=price
#     def total_bill(self,price,quantity):
#         self.bill=quantity*price
#         print("total bill :",self.bill)
#     def order_summary(self,customer_name,food_item,quantity,price):
#         print("name :",self.customer_name)
#         print("food purchased :",self.food_item)
#         print("quantity :",self.quantity)
#         print("price of each product :",self.price)
#         print("total bill :",self.bill)
# customer=Food_order("sethu","biriyani",2,150)
# customer.total_bill()
# customer.order_summary()

class Course:
    def __init__(self,course_name,base_fee):
        self.course_name=course_name
        self.base_fee=base_fee
class Online_course(Course):
    # print("online course has 10% fee reduction")
    def course_fees(self):
        self.fees=(self.base_fee*(10/100))
        print("fee reduction in online course :",self.fees)
class Classroom_course(Course):
    # print("classroom course has a fixed lab fee")
    def classroom(self):
        self.classfees=self.base_fee + 1000
        print("fees of classroom :",self.classfees)
fees1=Course("python",10000)
fees1.course_fees()
fees1.classroom()
        

# SECTION-4
def reminder():
    name=input("enter your name")
    activity=input("enter your activity")



password=input("enter a password")
digit=1
uppercase=1
def password():
    for i in password:
        if i<8:
            print("need min 8 characters")
        elif digit not in i:
            print("need atleast one digit")
        elif uppercase not in i:
            print("need an uppercase letter")
        else:
            print("successfully created a password")
    else:
        print("invalid format")
        

# SECTION-1
# 2 question
# choice=1
# print (choice=1"1.chaya\n"
#       choice=2 "2.biriyani\n"
#       choice=3 "3.mandhi\n"
#       choice=4 "4.meals"
# if (choice ==1):
#     print("you purchased chaya")
# elif choice ==2:
#     print("you purchased biriyani")
# elif choice==3:
#     print("you have purchased mandhi")
# elif choice==4:
#     print("you have purchased meals")

# item_name=int(input("enter your choice"))
# quantity=int(input("enter the quantity"))
# price=int(input("enter the price"))
# total_price=quantity*price
# print("total price :",total_price)

# 3 question
# adult_ticket_price=200;
# child_ticket_price=100;

# int(input(print("enter you age")));
# if age>18:
# print("you are adult,but adult tickets");
# else age<18:
# print("you are a child,but child tickets"):

# adult_tickets=int(input("enter the num of adult tickets"));
# totaladult_ticket_price=adult_ticket_price*adult_tickets;
# print("total adult ticket price",totaladult_ticket_price);
# child_tickets=int(input("rnter the num og child tickets"));
# totalchild_ticket_price=child_ticket_price*child_tickets;
# print("total child ticket price",totalchild_ticket_price);
# total_collection=totaladult_ticket_price+totalchild_ticket_price;
# print("total collection",total_collection);
# total_tickets=adult_tickets_child_tickets;
# average_collection=total_collection/total_tickets;
# print("average_collection :",average_collection)

pincode1= 683572
pincode2=683574
pincode3=683576
pin=int(input("enter your pincode"))
if pin==pincode1 or pin==pincode2 or pin==pincode3:
    print("product delivered to your given pincode")
else:
    print("delivery is not available to the given pincode")

        