"this script processes Excel files in the 'file' directory,renames two data and removes specific columns, and saves the modified data as CSV files."


import pandas as pd
import os
from glob import glob

xlsx_files = glob("file/*.xlsx")

for file_path in xlsx_files:
    file_name = os.path.splitext(os.path.basename(file_path))[0]
    df = pd.read_excel(file_path)
    df = df.drop(df.columns[2:11], axis=1)
    df.columns = ['EV_CISLO', 'TECH_CISLO'] + df.columns[2:].tolist()
    output_path = f"{file_name}.csv"
    df.to_csv(output_path, sep=";", index=False, encoding='utf-8-sig')
    print(f"Zpracováno: {file_name}.csv")