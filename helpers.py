import random


def random_email():
    num = random.randint(100, 999)
    return f'test{num}@mail.ru'


def random_password():
    num = random.randint(100, 999)
    return f'TEst{num}#_!'
