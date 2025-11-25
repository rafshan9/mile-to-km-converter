from tkinter import *

#creating the window
window = Tk()
window.title("Mile to kilometer Converter")
window.config(padx=40, pady=40)

              
#creating the labels
#equal to lable
equal_to_label = Label(text="is equal to")
equal_to_label.grid(column=0, row=1)             
#Miles lable
miles_label = Label(text="Miles")
miles_label.grid(column=2, row=0)             
#Km  lable
km_label = Label(text="Km")
km_label.grid(column=2, row=1)    
#result lable
result_label = Label(text="0")
result_label.grid(column=1, row=1)  

#creating inputs and actions 
miles_input = Entry(text= "0",width=7)
miles_input.grid(column=1, row=0)

#method to do the conversion
def miles_to_km():
    miles = float(miles_input.get())
    km = 1.69 * miles
    result_label.config(text=f"{km}")

button = Button(text="Calculate", command = miles_to_km)
button.grid(column=1, row=2)
                 



                      
#keep the window open          
window.mainloop()