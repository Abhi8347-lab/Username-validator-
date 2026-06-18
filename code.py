username = input('Enter usrname:')
if len(username)<5:
    print('username should have more than 5 characters')
elif not username.find(' ') == -1:
     print('There should not be any space between username')
elif not username.isalpha() :
     print('Username should contain only alaphabets')
else :
     print(f'Welocme {username}')
