while True:
    print('Yoshingizni kiriting:')
    age = input()
    if age.isdecimal():
        break
    print('Iltimos, yoshingizni raqam shaklida kiriting.')

while True:
    print('Yangi parol tanlang (faqatgina harf va raqam):')
    password = input()
    if password.isalnum():
        break
    print('Parol faqat harf va raqamdan iborat bo‘lishi kerak.')
