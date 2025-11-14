print("welcome user")
def run():
    print("press 1 to continue")
    print("press 2 to exist")
a=int(input("press number to continue and exit"))
if a==1:
      print("welcome to library")
elif a==2:
          print("thanks for visit")


#Or
def book():
  print("press 1 for english")
  print("press 2 for maths")
  print("press 3 for physics")
  print("press 4 for python")
b=int(input("enter book number to continue"))
if b==1:
    print("english:written by robert frost")
elif b==2:
    print("maths:N.p bali")
elif b==3:
    print("physics: rotational ")
elif b==4:
    print("python:pandas")'''
print("welcome the users")
def run():
    print("press 1 to continue")
    print("press 2 to exit")
    a=int(input("press number to continue and exit"))

    if a==1:
        book()
    elif a==2:
        print("thanks for visit")


def book():
    print(" press 1 for book: psychology of money")
    print("press 1 for book1")
    print("press 1 for book1")
    print("press 1 for book1")
    print("press 1 for book1")
    b=int(input("enter book number to continue "))
    if b==1 :
          print("psychology of money:--The Psychology of Money  is the study of how our behaviours",
                "emotions, and mental biases influence our financial decisions, rather than one intelligence",
                "or financial knowledge. The book and related concepts suggest that financial success is less about complex"
                "formulas and more about managing your own psychological tendencies to make sound financial choices. Key takeaways",
                "often include the importance of behaviour over intelligence, understanding the impact of personal hiatory, controlling",
                "emotions like fear and greed",
                "and recognizing that saving consistently and controlling spending are more crucial than high income or investment returns")
    elif b==2:
        print("book2--description")

book()
