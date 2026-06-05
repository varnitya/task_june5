import pandas as pd

def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> pd.DataFrame:
    temp = person.merge(address, how='left', on='personId')
    return temp[['firstName', 'lastName', 'city', 'state']]
    