#Python and SQL
#this program creates a txt file contaning data from a MySQL database

import mysql.connector
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import simpledialog



class myGUI:
  def __init__(self):
     self.main_window = tk.Tk()
     self.main_window.title("Epic Seven Data Base")

     self.text_area = tk.Text(self.main_window, wrap=tk.WORD, width=60, height=20)
     self.fire_button = tk.Button(self.main_window, text = 'Fire Heros', command = self.fire_heros)
     self.ice_button = tk.Button(self.main_window, text = 'Ice Heros', command = self.ice_heros)
     self.earth_button = tk.Button(self.main_window, text = 'Earth Heros', command = self.earth_heros)
     self.dark_button = tk.Button(self.main_window, text = 'Dark Heros', command = self.dark_heros)
     self.light_button = tk.Button(self.main_window, text = 'Light Heros', command = self.light_heros)
     self.all_button = tk.Button(self.main_window, text = 'All Heros', command = self.all_heros)
     self.quitbutton = tk.Button(self.main_window,text='QUIT',bg='red',command=self.main_window.destroy,relief='solid',borderwidth=4)
     self.addbitton = tk.Button(self.main_window,text='Add Hero',command= self.add_heros)
 

     
     self.text_area.pack(padx=10, pady=10)
     self.fire_button.pack(padx = 5, pady= 5,side='left')
     self.ice_button.pack(padx = 5, pady= 5, side='left')
     self.earth_button.pack(padx = 5, pady= 5, side='left')
     self.all_button.pack(padx = 5, pady= 5, side='right')
     self.dark_button.pack(padx = 5, pady= 5, side='right')
     self.light_button.pack(padx = 5, pady= 5, side='right')
     self.quitbutton.pack(pady=5,padx=5)
     self.addbitton.pack(padx=5,pady=5)

     
     
      
     with open('ES_Heros.txt','r') as file:
        file_content = file.read()
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, file_content)
     



        
     self.main_window.mainloop()

  def SQL_Edit(self,Query):
     mybd = mysql.connector.connect(
      host = 'localhost',
      user = 'root',
      password = 'My_BirthDay123456789',
      database = 'es_heros'
    )

     mycursor = mybd.cursor()

     #This line can excute querys 
     mycursor.execute(Query)
     results = mycursor.fetchall()
     return results
  
  def fire_heros(self, event=None):
     FHeros = self.SQL_Edit("Select Heros_name, Heros_roll, Heros_rank From heros Where Heros_element Like 'Fire'")

     result = "\n".join(map(str,FHeros))

     self.text_area.delete(1.0, tk.END)
     self.text_area.insert(tk.END, result)

     self.text_area.pack(padx=10, pady=10)
    
  def ice_heros(self, event=None):
     FHeros = self.SQL_Edit("Select Heros_name, Heros_roll, Heros_rank From heros Where Heros_element Like 'Ice'")

     result = "\n".join(map(str,FHeros))

     self.text_area.delete(1.0, tk.END)
     self.text_area.insert(tk.END, result)

     self.text_area.pack(padx=10, pady=10) 

  def earth_heros(self, event=None):
     FHeros = self.SQL_Edit("Select Heros_name, Heros_roll, Heros_rank From heros Where Heros_element Like 'Earth'")

     result = "\n".join(map(str,FHeros))

     self.text_area.delete(1.0, tk.END)
     self.text_area.insert(tk.END, result)

     self.text_area.pack(padx=10, pady=10)

  def dark_heros(self, event=None):
     FHeros = self.SQL_Edit("Select Heros_name, Heros_roll, Heros_rank From heros Where Heros_element Like 'Dark'")

     result = "\n".join(map(str,FHeros))

     self.text_area.delete(1.0, tk.END)
     self.text_area.insert(tk.END, result)

     self.text_area.pack(padx=10, pady=10)

  def light_heros(self, event=None):
     FHeros = self.SQL_Edit("Select Heros_name, Heros_roll, Heros_rank From heros Where Heros_element Like 'Light'")

     result = "\n".join(map(str,FHeros))

     self.text_area.delete(1.0, tk.END)
     self.text_area.insert(tk.END, result)

     self.text_area.pack(padx=10, pady=10)

  def all_heros(self, event=None):
     FHeros = self.SQL_Edit("Select * From heros")

     result = "\n".join(map(str,FHeros))

     self.text_area.delete(1.0, tk.END)
     self.text_area.insert(tk.END, result)

     self.text_area.pack(padx=10, pady=10)
  
  def add_heros(self,event=None):

     H_name = simpledialog.askstring("Add Hero Window", "Enter Hero's Name:")
     H_element = simpledialog.askstring("Add Hero Window", "Enter Hero's Element:")
     H_class = simpledialog.askstring("Add Hero Window", "Enter Hero's Class:")
     H_rank = simpledialog.askstring("Add Hero Window", "Enter Hero's Star Rank:")

     print(H_name,H_element,H_class,H_rank)
    




     





if __name__ == '__main__':
    mygui = myGUI()

