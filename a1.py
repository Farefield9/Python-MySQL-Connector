import pandas as pd
import mysql.connector as ms 
a = ms.connect(host = 'localhost', passwd = 'your_password', user = 'root', database = 'a')
if a.is_connected():
    b = pd.read_sql('select * from stu;', a)
    print(b)
