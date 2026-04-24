import tkinter as tk
from tkinter import messagebox

people = {}

def add_person():
    name = person_entry.get()
    if name:
        people[name] = 0
        update_display()
        person_entry.delete(0, tk.END)

def add_expense():
    payer = payer_entry.get()
    
    if payer not in people:
        messagebox.showerror("Error", "Person not found")
        return

    try:
        amount = float(amount_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid amount")
        return

    split = amount / len(people)

    for person in people:
        if person == payer:
            people[person] += amount - split
        else:
            people[person] -= split

    update_display()
    payer_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def update_display():
    result_box.delete(0, tk.END)
    for person, balance in people.items():
        result_box.insert(tk.END, f"{person}: ₹{balance:.2f}")

def show_settlements():
    settlements = ""
    creditors = []
    debtors = []

    for person, balance in people.items():
        if balance > 0:
            creditors.append([person, balance])
        elif balance < 0:
            debtors.append([person, -balance])

    for debtor in debtors:
        for creditor in creditors:
            if debtor[1] == 0:
                break

            amount = min(debtor[1], creditor[1])
            settlements += f"{debtor[0]} owes {creditor[0]} ₹{amount:.2f}\n"

            debtor[1] -= amount
            creditor[1] -= amount

    if settlements == "":
        settlements = "All settled!"

    messagebox.showinfo("Settlements", settlements)

# UI
root = tk.Tk()
root.title("Expense Splitter")

tk.Label(root, text="Add Person").pack()
person_entry = tk.Entry(root)
person_entry.pack()
tk.Button(root, text="Add Person", command=add_person).pack()

tk.Label(root, text="Add Expense").pack()
payer_entry = tk.Entry(root)
payer_entry.pack()
amount_entry = tk.Entry(root)
amount_entry.pack()
tk.Button(root, text="Add Expense", command=add_expense).pack()

tk.Button(root, text="Show Settlements", command=show_settlements).pack()

tk.Label(root, text="Balances").pack()
result_box = tk.Listbox(root, width=40)
result_box.pack()

root.mainloop()
