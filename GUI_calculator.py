import tkinter as tk

#function to update the expression in the input feild 
def press(key):
    current =equation.get()
    equation.set(current+ key)

#function to evaluate the final expression
def calculate():
    try:
        result = str(eval(equation.get()))
        equation.set(result)
        
    except:
        equation.set('Error')


#function to clear the input field
        
def clear():
    equation.set("")

#creating the main window     
root= tk.Tk ()
root.title('calculator')

#stringVar to store the expression 
equation = tk.StringVar()

#input field for displaying the expression and result
input_field = tk.Entry(root,textvariable=equation,font=('Arial',20), bd=10,insertwidth=2,width=14,borderwidt=4)
input_field.grid(columnspan=4)

#button layout
buttons=[
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

#Adding buttons to the window 
row= 1
col= 0
for button in buttons:
 
    if button == 'C':
        tk.Button(root,text=button,padx=20,pady=20,font=('Arial', 18),command=clear).grid(row=row,column=col)
    elif button =='=':
        tk.Button(root,text=button,padx=20, pady=20, font=('Arial', 18),command=calculate).grid(row=row,column=col)
    else:
        tk.Button(root,text=button,padx=20, pady=20,font=('Arial', 18),
                 command= lambda key=button: press(key)).grid(row=row, column=col)
        

    col +=1
    if col > 3:
        col =0
        row +=1

#Run the GUI
root.mainloop()
