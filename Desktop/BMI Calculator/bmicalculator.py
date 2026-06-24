from tkinter import*

window = Tk()

window.configure(bg="#EAF6F6")

window.title("BMI Calculator")
window.geometry("450x400")

def validate_input(value):
    if value == "":
        return True
    
    try:
        float(value)
        return True
    
    except ValueError:
        return False

def calculate_bmi():

    try:
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        if weight <= 0 or height_cm <=0:
            
            result_label.config(text="Weight and Height must be greatar than 0")
            return


        height_cm = height_cm / 100

        bmi = weight / (height_cm**2)

        if bmi < 18.5:
            category = "Underweight"

        elif bmi < 25:
            category = "Normal Weight"

        elif bmi < 30:
            category = "Over Weight"

        else:
            category = "Obese"

        if category == "Normal Weight":
            color = "green"
        elif category == "Underweight":
            color = "blue"
        elif category == "Over Weight":
            color = "orange"    
        else:
            color = "red"            

        result_label.config(text=f"BMI: {bmi:.2f}\nCategory: {category}", fg=color)
    
    except:
        result_label.config(text="Please enter valid values")


def clear_fields():

    weight_entry.delete(0, END)
    height_entry.delete(0, END)

    result_label.config(text="", fg="black")

validate = window.register(validate_input)    

title_label = Label(window, text="BMI Calculator", font=("Arial", 18, "bold"), bg="#EAF6F6", fg="#1B4965")

title_label.pack(pady=10)

Label(window, text="Enter weight (kg)", bg="#EAF6F6").pack()

weight_entry = Entry(window, width=25, font=("Arial", 11), validate="key", validatecommand=(validate,"%P"))
weight_entry.pack(pady=5)

Label(window, text="Enter Height (cm)", bg="#EAF6F6").pack()
height_entry = Entry(window, width=25, font=("Arial", 11), validate="key", validatecommand=(validate, "%P"))
height_entry.pack(pady=5)

Button(window,text="Calculate BMI", command= calculate_bmi, font=("Arial", 10, "bold"), padx=10, pady=5).pack(pady=10)

Button(window, text="Clear All", command=clear_fields).pack(pady=5)

result_label = Label(window, text="", font=("Arial", 14, "bold"), bg="#EAF6F6")
result_label.pack(pady=10)

Label(window, text="Developed by Abhishek", bg="#EAF6F6", fg="gray").pack(side="bottom", pady=10)

window.mainloop()
