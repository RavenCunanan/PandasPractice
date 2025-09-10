import pandas as pd

data = [
    ['Raven', 26, 11111, 'Aries'],
    ['Mike', 25, 11112, 'Demon'],
    ['Ramon', 25, 111311, 'Devil'],
    ['David', 25, 111153, 'Monkey'],
]

df = pd.DataFrame(data, columns=['name', 'age', 'phone_number', 'astrological_sign'])

df
