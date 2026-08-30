import random


def generate_user_data():
    return {
        'email': f'user{random.randint(100000, 999999999)}@example.com',
        'password': f'password{random.randint(100000, 999999999)}',
        'name': f'user{random.randint(100000, 999999999)}'
    }