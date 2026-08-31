import os.path

import pandas as pd


class DataManager:

  def __init__(self, file_name):
    self.file_name = f"{file_name}.csv"

    if not os.path.exists(self.file_name):
      with open(self.file_name, "w", encoding="utf-8") as file:
        file.write("Date,Category,Price,ExpenseName\n")

  def addexpense(self, date, category, price, expense_name):
    with open(self.file_name, "a", encoding="utf-8") as file:
      file.write(f"{date},{category},{price},{expense_name}\n")

  def getexpense(self):
    return pd.read_csv(self.file_name, encoding="utf-8")

  def deleteexpense(self,index):
    rm=pd.read_csv(self.file_name, encoding="utf-8")
    rm.drop(index,inplace=True)
    rm.to_csv(self.file_name,index=False,encoding="utf-8")

  def totalexpense(self):
    df=pd.read_csv(self.file_name, encoding="utf-8")
    sumcol=df["Price"].sum()
    return sumcol

  def getaverage(self,category):
    df=pd.read_csv(self.file_name, encoding="utf-8")
    avg = df[df["Category"] == category]["Price"].mean()
    return avg

def get_csv_files():
  return [file for file in os.listdir() if file.endswith(".csv")]