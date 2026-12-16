import random

digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_'
confused_sym = 'il1Lo0O'

chars = ''

amount = int(input('Сколько паролей создать? '))
lenght = int(input('Какая длина одного пароля? ')) 

include_dig = input('Включать ли "0123456789"? ')
if include_dig.lower() == 'да':
    chars += digits
  
include_low_let = input('Включать ли "abcdefghijklmnopqrstuvwxyz"? ')
if include_low_let.lower() == 'да':
    chars += lowercase_letters

include_upp_let = input('Включать ли "ABCDEFGHIJKLMNOPQRSTUVWXYZ"? ')
if include_upp_let.lower() == 'да':
    chars += include_upp_let

include_punctuation = input('Включать ли "!#$%&*+-=?@^_"? ') 
if include_punctuation.lower() == 'да':
    chars += include_punctuation

exclude = input('Исключить ли неоднозначные символы: "il1Lo0O"? ')
if exclude.lower() == 'да':
    chars = chars.replace('i', '')
    chars = chars.replace('l', '')
    chars = chars.replace('1', '')
    chars = chars.replace('L', '')
    chars = chars.replace('o', '')
    chars = chars.replace('0', '')
    chars = chars.replace('O', '')

def generate_password(lenght, chars):
    passwords = []
    for i in range(amount):
        password = random.sample(chars, lenght)
        passwords.append(''.join(password))
    return passwords

for char in generate_password(lenght, chars):
    print(char)