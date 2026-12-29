#WAP to enter day name and check it is weekend or working day...

day=input("Enter day:")
if day=='SATURDAY' or day=='SUNDAY' or day=='saturday' or day=='sunday':
    print('Weekend')
else:
    print('Working Day')