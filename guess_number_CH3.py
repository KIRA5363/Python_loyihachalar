# Raqamni oylab top uyini.
import random
secret_number = random.randint(1, 20)
print(' Men oylayapman 1 va 20 sonlarini orasidagi raqamni.')

# uyinchidan 6 marta raqam aytishni sorash
for guesses_taken in range(1, 7):
    print(' Oylab korib toping')
    guess = int(input('>'))

    if guess < secret_number:
        print(' Sizning aytkan raqamiz juda kichik.')
    elif guess > secret_number:
        print(' Sizning aytkan raqamiz juda katta.')
    else:
        break # Gap yoq siz togri topdiz bu safar jigar!

if guess == secret_number:
    print('Gap yoq! Siz buni uddaladizngiz ' + str(guesses_taken) + ' Siz raqamni topdingiz!')
else:
    print(' Afsus-ki. Raqamni topa olmading bu ' + str(secret_number))

