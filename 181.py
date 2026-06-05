import pandas as pd

def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    temp = employee.merge(employee, how='inner', left_on='managerId', right_on='id')
    return temp[temp['salary_x'] > temp['salary_y']]['name_x'].reset_index().rename(columns={'name_x':'Employee'}).drop('index', axis=1)