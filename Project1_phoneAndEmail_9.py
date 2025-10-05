import pyperclip, re

# O'zbekiston telefon raqamlarini aniqlovchi regex
phone_re = re.compile(r'''(
    (\+?998[\s\-]?)?              # +998 kodi ixtiyoriy
    (\(?\d{2,3}\)?[\s\-]?)?       # operator kodi (91, 93 va h.k.)
    \d{3}[\s\-]?\d{4}             # 7 xonali raqam
)''', re.VERBOSE)

# Email uchun regex
email_re = re.compile(r'''(
    [a-zA-Z0-9._%+-]+       # Username
    @                      # @ belgisi
    [a-zA-Z0-9.-]+         # Domen
    (\.[a-zA-Z]{2,4})      # .com, .net va boshqalar
)''', re.VERBOSE)

# Clipboarddan matn olish
text = str(pyperclip.paste())

matches = []

# Telefon raqamlarini topish
for group in phone_re.findall(text):
    matches.append(group[0])

# Email manzillarini topish
for groups in email_re.findall(text):
    matches.append(groups[0])

# Natijalarni clipboardga nusxalash
if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('Copied to clipboard:')
    print('\n'.join(matches))
else:
    print("Hech qanday telefon raqami yoki email topilmadi.")

import pyperclip

pyperclip.copy("""
Salom, men bilan (998) 93-836-7624 yoki shahlo.329@example.uz orqali bog‘laning.
Salom, men bilan (998) 91-755-6129 yoki javohir.766@yahoo.com orqali bog‘laning.
... (yana 100 qator)
""")
