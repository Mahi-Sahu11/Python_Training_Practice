# How many types of arguments we pass in function..

# 1. Positional Argument
# 2. Keyword Argument
# 3. Default Argument
# 4. Variable Length Argument / Variable number of Argument

#-------------------------1. POSITIONAL ARGUMENT---------------------#
def information(firstName,lastName):
    print(firstName)
    print(lastName)

information("Mahi","Sahu")

#------------------------2. KEYBOARD ARGUMENT-------------------------#
def information(firstName,lastName):
    print(firstName)
    print(lastName)

firstName="Mahi"
lastName="Sahu"
information(firstName,lastName)

#------------------------3. DEFAULT ARGUMENT-------------------------#
def cityName(city='Nashik'):
    print(city)

cityName('Mumbai')
cityName('Pune')
cityName()

#------------------------4. VARIABLE LENGTH ARGUMENT-------------------------#
def cityNames(*name):
    print(name)

cityNames('Pune','Nagpur','Nashik','Amravati')