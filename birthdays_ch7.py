birthdays = { 'Sardor' : 'Iyun 18', 'Ali': 'Fevral 9', 'Qobil': 'Yanvar 9'}

while True:
    print(' Ism kiriting: (blank to quit)')
    name = input()
    if name == ' ':
        break

    if name in birthdays:
        print(birthdays[name] + ' chi kuni tugilgan ' + name)
    else:
        print(' Men bu sanada tugilgan kun haqida malumotga ega emasman' + name)
        print(' Ularni tugilgan kunlari qachon?')
        bday = input()
        birthdays[name] = bday
        print(' Tugilgan kun malumotlar bazasi yangilandi.')
