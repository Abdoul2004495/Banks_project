
from bs4 import BeautifulSoup
import requests
import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime


url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
response = requests.get(url)

table_attributes = ['Name', 'MC_Billion']
soup = BeautifulSoup(response.text, 'html.parser')

tables = soup.find_all('tbody')

print("Number of tbody elements:", len(tables))

for i, table in enumerate(tables):
    print(f"\n--- TABLE {i} ---")

    rows = table.find_all('tr')
    print("Number of rows:", len(rows))

    for row in rows[:3]:
        col = row.find_all(['td', 'th'])
        print([cell.get_text(strip=True) for cell in col])