import random
simvols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
number = int(input ('Количество паролей:') )
lenght = int(input('Длина строки:'))
for x in range (number):
    password = ''

    for i in range (lenght):
        password += random.choice(simvols)
        print (password)