import pandas as pd

users = pd.read_csv('data/users_new.csv')
courses = pd.read_csv('data/courses_new.csv')
transactions = pd.read_csv('data/transactions_new.csv')

print(users)
print(courses)
print(transactions)