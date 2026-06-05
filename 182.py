import pandas as pd

def duplicate_emails(person: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(person[person.duplicated(subset='email')]['email'].unique(), columns=['Email'])
    