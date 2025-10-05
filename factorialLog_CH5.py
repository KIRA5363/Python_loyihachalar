import logging

# Fix 1: Use correct format key for timestamp
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

logging.debug('Programmani boshlash')

def factorial(n):
    logging.debug('Faktorialni boshlash(' + str(n) + ')')
    total = 1
    for i in range(1, n + 1):  # Fix 2: Start from 1, not 0
        total *= i
        # Fix 3: Convert total to string for logging
        logging.debug('i qiymati: ' + str(i) + ', total: ' + str(total))
    logging.debug('Faktorial yakuni(' + str(n) + ')')
    return total

print(factorial(15))

logging.debug('Programma yakunlandi')
