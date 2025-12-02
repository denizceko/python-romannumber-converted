from tkinter import *

window = Tk()
window.title("Roman Number to Integer")
window.minsize(width=300, height=300)
window.config(pady=30)

numberLabel = Label(text = "Enter Roman Number")
numberLabel.pack(pady=5)

numberEntry = Entry(width=15)
numberEntry.pack(pady=5)

romain_number = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500 ,'M': 1000}


def btnToInteger():
    roman = numberEntry.get().upper()
    int_value = 0

    for i in range(len(roman)):
        if roman == "" or roman[i] not in romain_number:
            calculateLabel.config(text="Enter your roman number")
        else:
            if i + 1 < len(roman) and romain_number[roman[i]] < romain_number[roman[i + 1]]:
                int_value -= romain_number[roman[i]]
            else:
                int_value += romain_number[roman[i]]
            calculateLabel.config(text=f"{roman}: {int_value}")


btn = Button(text="Convert to Integer", command=btnToInteger)
btn.pack(pady=5)

calculateLabel = Label()
calculateLabel.pack(pady=5)

window.mainloop()


