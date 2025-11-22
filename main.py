marks_1=int(input("what is your grade for math: "))
marks_2=int(input("what is your grade for science"))
marks_3=int(input("what is your grade for reading"))
marks_4=int(input("what is your grade for history"))
marks_5=int(input("what is your grade for language"))
average=((marks_1+marks_2+marks_3+marks_4+marks_5)/5)
print("your average is",average)
if 91<=average<=100:
    print("your grade is A1")
elif 81<=average<=90:
    print("your grade is A2")
elif 71<=average<=80:
    print("your average is B1")
elif 61<=average<=70:
    print("your average is B2")
elif 51<=average<=60:
    print("your average is C1")
elif 41<=average<=50:
    print("your average is C2")
elif 31<=average<=40:
    print("your average is D1")
elif 21<=average<=30:
    print("your average is D2")
elif 11<=average<=20:
    print("your average is E1")
else:
    print("your average is E2")