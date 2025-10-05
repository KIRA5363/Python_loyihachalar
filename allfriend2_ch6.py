friend_names = []

while True:
    print('Dostingni ismini kirgiz ' + str(len(friend_names) + 1) +
          ' (yoki shunchaki bosh qoldir):')
    name = input()
    if name == '':
        break
    friend_names = friend_names + [name]  # Listga yangi ism qo‘shish

print('Dostlarimni ismlari:')
for name in friend_names:
    print('  ' + name)
