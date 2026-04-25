from tkinter import Tk, Entry, Button, StringVar

class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")
        master.geometry("300x400")
        master.configure(bg="brown")
        master.resizable(False, False)

        self.equation = StringVar()
        self.entry_value = ''
        
        # Entry field pixels mein fix width aur height ke sath
        Entry(width=17, bg="#fff", font=("Arial", 28), textvariable=self.equation).place(x=0, y=0, width=300, height=60)

        # Row 1 (y=60)
        Button(text="C", relief="flat", bg="white", font=("Arial", 14), command=self.clear).place(x=0, y=60, width=75, height=68)
        Button(text="%", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("%")).place(x=75, y=60, width=75, height=68)
        Button(text="/", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("/")).place(x=150, y=60, width=75, height=68)
        Button(text="*", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("*")).place(x=225, y=60, width=75, height=68)

        # Row 2 (y=128)
        Button(text="7", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("7")).place(x=0, y=128, width=75, height=68)
        Button(text="8", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("8")).place(x=75, y=128, width=75, height=68)
        Button(text="9", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("9")).place(x=150, y=128, width=75, height=68)
        Button(text="-", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("-")).place(x=225, y=128, width=75, height=68)

        # Row 3 (y=196)
        Button(text="4", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("4")).place(x=0, y=196, width=75, height=68)
        Button(text="5", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("5")).place(x=75, y=196, width=75, height=68)
        Button(text="6", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("6")).place(x=150, y=196, width=75, height=68)
        Button(text="+", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("+")).place(x=225, y=196, width=75, height=68)

        # Row 4 (y=264)
        Button(text="1", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("1")).place(x=0, y=264, width=75, height=68)
        Button(text="2", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("2")).place(x=75, y=264, width=75, height=68)
        Button(text="3", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("3")).place(x=150, y=264, width=75, height=68)
        
        # '=' button do rows ki jagah lega
        Button(text="=", relief="flat", bg="#FFA500", fg="white", font=("Arial", 14), command=self.solve).place(x=225, y=264, width=75, height=136)

        # Row 5 (y=332)
        Button(text="0", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show("0")).place(x=0, y=332, width=150, height=68)
        Button(text=".", relief="flat", bg="white", font=("Arial", 14), command=lambda:self.show(".")).place(x=150, y=332, width=75, height=68)

    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ''
        self.equation.set(self.entry_value)

    def solve(self):
        try:
            result = eval(self.entry_value)
            self.equation.set(result)
            self.entry_value = str(result)  # Is se aap result par mazeed calculation kar sakenge
        except:
            self.equation.set("Error")
            self.entry_value = ''

if __name__ == "__main__":
    root = Tk()
    my_gui = Calculator(root)
    root.mainloop()

---
