name=input("enter your name:")
print("hello..." + name)    

ask=input("do u want to know about ur zodiac sign? (yes/no):")
if ask == "yes" or ask == "YES":
    print("okay then let's discuss about ur about birth of the date")
    birth_date=int(input("what is ur date of birth:"))
    birth_month=int(input("what is ur birth month:"))
    birth_year=int(input("what is ur birth year:"))
    print("ur birth date is " + str(birth_date) + "/" + str(birth_month) + "/" + str(birth_year)   + " " + name)
if ask == "no" or ask == "NO":
    print("okay then have a nice day ")
    exit()

if (birth_month==3 and birth_date >=21) or (birth_month==4 and birth_date<=19):
    print("ur zodiac sign is Aries")
elif (birth_month==4 and birth_date >=20) or (birth_month==5 and birth_date<=20):
    print("ur zodiac sign is Taurus")   
elif (birth_month==5 and birth_date >=21) or (birth_month==6 and birth_date<=20):
    print("ur zodiac sign is Gemini")
elif (birth_month==6 and birth_date >=21) or (birth_month==7 and birth_date<=22):
    print("ur zodiac sign is Cancer")
elif (birth_month==7 and birth_date >=23) or (birth_month==8 and birth_date<=22):
    print("ur zodiac sign is Leo")
elif (birth_month==8 and birth_date >=23) or (birth_month==9 and birth_date<=22):
    print("ur zodiac sign is Virgo")
elif (birth_month==9 and birth_date >=23) or (birth_month==10 and birth_date<=22):
    print("ur zodiac sign is Libra")
elif (birth_month==10 and birth_date >=23) or (birth_month==11 and birth_date<=21):
    print("ur zodiac sign is Scorpio")  
elif (birth_month==11 and birth_date >=22) or (birth_month==12 and birth_date<=21):
    print("ur zodiac sign is Sagittarius")
elif (birth_month==12 and birth_date >=22) or (birth_month==1 and birth_date<=19):
    print("ur zodiac sign is Capricorn")
elif (birth_month==1 and birth_date >=20) or (birth_month==2 and birth_date<=18):
    print("ur zodiac sign is Aquarius")
elif (birth_month==2 and birth_date >=19) or (birth_month==3 and birth_date<=20):
    print("ur zodiac sign is Pisces")
else:    print("invalid input")

