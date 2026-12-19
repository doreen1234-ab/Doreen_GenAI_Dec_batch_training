username=input('Enter your username: ')
length=len(username)  #stores number of characters in username
if(length<5):
    print('Username invalid! Must contain at least 5 characters')

elif(username.isspace()):       #checks if username contains only spaces
    print('Username invalid! Must not contain only spaces')

elif(username=='admin' or username=='ADMIN'):
    print('Username invalid! Must not be equal to admin')

else:
    print('Username is valid!')
