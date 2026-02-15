#connect to database
import sqlite3  
conn = sqlite3.connect('test.db')
print("Opened database successfully")
#Create a table
#conn.execute('''CREATE TABLE STUDENT(ID INT NOT NULL,NAME TEXT NOT NULL,AGE INT NOT NULL,ADDRESS CHAR(50),MARKS INT NOT NULL);''')
#print("Table created successfully")
conn.execute("INSERT INTO STUDENT (ID,NAME,AGE,ADDRESS,MARKS) VALUES (1, 'Paul', 32, 'California', 200 );")
conn.execute("INSERT INTO STUDENT (ID,NAME,AGE,ADDRESS,MARKS) VALUES (2, 'Allen', 25, 'Texas', 150 );")
conn.execute("INSERT INTO STUDENT (ID,NAME,AGE,ADDRESS,MARKS) VALUES (3, 'Teddy', 23, 'Norway', 200 );")
conn.execute("INSERT INTO STUDENT (ID,NAME,AGE,ADDRESS,MARKS) VALUES (4, 'Mark', 25, 'Rich-Mond ', 650 );")
conn.execute("INSERT INTO STUDENT (ID,NAME,AGE,ADDRESS,MARKS) VALUES (5, 'David', 27, 'Texas', 850 );")
conn.commit()
print("Records created successfully")
conn.close()