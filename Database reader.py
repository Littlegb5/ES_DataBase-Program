import mysql.connector
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog

def edit_file():
  mybd = mysql.connector.connect(
      host = 'localhost',
      user = 'root',
      password = 'My_BirthDay123456789',
      database = 'es_heros'
)

  mycursor = mybd.cursor()

  #This line can excute querys 
  mycursor.execute("SELECT * FROM heros")

  #results = mycursor.fetchall()


  outfile = open('ES_Heros.txt','w')
  for x in mycursor:
    outfile.write(str(x)+'\n')

  print('File Updated')

edit_file()