# -*- coding: utf-8 -*-
"""
Created on Fri Mar 13 15:38:28 2026

@author: hirwa
"""


import customtkinter as ctk

class BankAccount:

    def __init__(self):
        self.balance=0

    def deposit(self,amount):
        self.balance+=amount
        return self.balance

    def withdraw(self,amount):
        if amount>self.balance:
            return "Insufficient Balance"
        else:
            self.balance-=amount
            return self.balance

    def check_balance(self):
        return self.balance

account=BankAccount()

app=ctk.CTk() 
app.geometry("800x350")   #change in geometru ti increase size from 400 to 800 to get to visible
app.title("Banking System")

amount_entry=ctk.CTkEntry(app,placeholder_text="Enter Amount")
amount_entry.pack(pady=40)  #change in pady from 20 to 40

result_label=ctk.CTkLabel(app,text="Balance: 0")
result_label.pack(pady=10)

def deposit(): 
    amt=int(amount_entry.get()) 
    bal=account.deposit(amt)
    result_label.configure(text=f"Balance: {bal}")

def withdraw(): 
    amt=int(amount_entry.get()) 
    bal=account.withdraw(amt)
    result_label.configure(text=f"Balance: {bal}")

def check_balance(): 
    bal=account.check_balance()
    result_label.configure(text=f"Balance: {bal}")

deposit_btn=ctk.CTkButton(app,text="Deposit",command=deposit)
deposit_btn.pack(pady=10)

withdraw_btn=ctk.CTkButton(app,text="Withdraw",command=withdraw)
withdraw_btn.pack(pady=10)

balance_btn=ctk.CTkButton(app,text="CheckBalance",command=check_balance) 
balance_btn.pack(pady=10)

app.mainloop()
