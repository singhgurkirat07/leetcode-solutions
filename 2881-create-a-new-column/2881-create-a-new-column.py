import pandas as pd

def createBonusColumn(employees: pd.DataFrame) -> pd.DataFrame:
    arr=[]
    for i in employees['salary']:
        arr.append(i*2)
    employees['bonus']=arr
    return employees