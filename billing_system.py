import tkinter as tk
from tkinter import ttk, messagebox

# Sample product inventory
products = {
    "Soap": {"price": 40, "quantity": 100},
    "Shampoo": {"price": 150, "quantity": 50},
    "Toothpaste": {"price": 60, "quantity": 80},
    "Hand Sanitizer": {"price": 90, "quantity": 60},
    "Tissue Paper": {"price": 30, "quantity": 120},
}

class BillingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Sanitary Store Billing System")
        self.root.geometry("700x600")
        self.root.configure(bg='#f0f8ff')
        
        # Current bill items
        self.current_bill = []
        self.total_amount = 0
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(title_frame, text="🏬 Sanitary Store Billing System", 
                font=('Arial', 18, 'bold'), bg='#2c3e50', fg='white').pack(pady=10)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#f0f8ff')
        main_container.pack(fill='both', expand=True, padx=20)
        
        # Left frame - Product entry
        left_frame = tk.Frame(main_container, bg='#f0f8ff')
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Product search section
        search_frame = tk.LabelFrame(left_frame, text="Product Search", 
                                    font=('Arial', 12, 'bold'), bg='#f0f8ff', padx=10, pady=10)
        search_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(search_frame, text="Product Name:", bg='#f0f8ff').pack(anchor='w')
        self.entry_product = tk.Entry(search_frame, font=('Arial', 11))
        self.entry_product.pack(fill='x', pady=5)
        
        ttk.Button(search_frame, text="🔍 Search Product", command=self.search_product).pack(pady=5)
        
        self.lbl_result = tk.Label(search_frame, text="", bg='#f0f8ff', fg='blue', 
                                  font=('Arial', 10, 'bold'))
        self.lbl_result.pack(pady=5)
        
        # Quantity entry section
        qty_frame = tk.LabelFrame(left_frame, text="Purchase Details", 
                                 font=('Arial', 12, 'bold'), bg='#f0f8ff', padx=10, pady=10)
        qty_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(qty_frame, text="Quantity:", bg='#f0f8ff').pack(anchor='w')
        self.entry_quantity = tk.Entry(qty_frame, font=('Arial', 11))
        self.entry_quantity.pack(fill='x', pady=5)
        
        btn_frame = tk.Frame(qty_frame, bg='#f0f8ff')
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="➕ Add to Bill", command=self.add_to_bill).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🧾 Generate Bill", command=self.generate_bill).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🔄 Reset", command=self.reset_all).pack(side='left', padx=5)
        
        # Available products section
        product_frame = tk.LabelFrame(left_frame, text="Available Products", 
                                     font=('Arial', 12, 'bold'), bg='#f0f8ff', padx=10, pady=10)
        product_frame.pack(fill='both', expand=True)
        
        columns = ('Product', 'Price', 'Stock')
        self.product_tree = ttk.Treeview(product_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.product_tree.heading(col, text=col)
            self.product_tree.column(col, width=80)
        
        scrollbar = ttk.Scrollbar(product_frame, orient='vertical', command=self.product_tree.yview)
        self.product_tree.configure(yscrollcommand=scrollbar.set)
        
        self.product_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Update product list
        self.update_product_list()
        
        # Right frame - Bill display
        right_frame = tk.LabelFrame(main_container, text="Current Bill", 
                                   font=('Arial', 12, 'bold'), bg='#f0f8ff', padx=10, pady=10)
        right_frame.pack(side='right', fill='both', expand=True)
        
        # Bill text widget
        self.bill_text = tk.Text(right_frame, height=20, width=40, font=('Courier', 10))
        self.bill_text.pack(fill='both', expand=True)
        
        # Total label
        self.lbl_total = tk.Label(right_frame, text="Total: ₹0", font=('Arial', 14, 'bold'), 
                                 bg='#f0f8ff', fg='green')
        self.lbl_total.pack(pady=10)
        
    def update_product_list(self):
        # Clear existing items
        for item in self.product_tree.get_children():
            self.product_tree.delete(item)
        
        # Add products to treeview
        for product, details in products.items():
            self.product_tree.insert('', 'end', values=(product, f"₹{details['price']}", details['quantity']))
    
    def search_product(self):
        product_name = self.entry_product.get().strip()
        if product_name:
            if product_name in products:
                product = products[product_name]
                self.lbl_result.config(
                    text=f"Found: {product_name}\nPrice: ₹{product['price']} | Stock: {product['quantity']}",
                    fg='green'
                )
                self.entry_quantity.focus()
            else:
                self.lbl_result.config(text="Product not found!", fg='red')
    
    def add_to_bill(self):
        product_name = self.entry_product.get().strip()
        try:
            qty = int(self.entry_quantity.get())
            if qty <= 0:
                messagebox.showwarning("Warning", "Please enter a valid quantity!")
                return
        except ValueError:
            messagebox.showwarning("Warning", "Please enter a valid quantity!")
            return
        
        if not product_name:
            messagebox.showwarning("Warning", "Please enter a product name!")
            return
            
        if product_name in products:
            if products[product_name]["quantity"] >= qty:
                price = products[product_name]["price"]
                total = price * qty
                
                # Add to current bill
                self.current_bill.append({
                    'name': product_name,
                    'quantity': qty,
                    'price': price,
                    'total': total
                })
                
                # Update bill display
                self.update_bill_display()
                
                # Clear entries
                self.entry_product.delete(0, tk.END)
                self.entry_quantity.delete(0, tk.END)
                self.lbl_result.config(text="")
                
                messagebox.showinfo("Success", f"Added {qty} {product_name}(s) to bill!")
                
            else:
                messagebox.showwarning("Warning", "Insufficient stock!")
        else:
            messagebox.showwarning("Warning", "Product not found!")
    
    def update_bill_display(self):
        self.bill_text.delete(1.0, tk.END)
        
        bill_header = "SANITARY STORE BILL\n"
        bill_header += "=" * 40 + "\n"
        bill_header += f"{'Item':<20}{'Qty':<5}{'Price':<10}{'Total':<10}\n"
        bill_header += "-" * 40 + "\n"
        
        self.bill_text.insert(tk.END, bill_header)
        
        self.total_amount = 0
        for item in self.current_bill:
            line = f"{item['name'][:18]:<20}{item['quantity']:<5}₹{item['price']:<9}₹{item['total']:<9}\n"
            self.bill_text.insert(tk.END, line)
            self.total_amount += item['total']
        
        bill_footer = "=" * 40 + "\n"
        bill_footer += f"{'Total Amount:':<30}₹{self.total_amount}\n"
        bill_footer += "=" * 40 + "\n"
        
        self.bill_text.insert(tk.END, bill_footer)
        self.lbl_total.config(text=f"Total: ₹{self.total_amount}")
    
    def generate_bill(self):
        if not self.current_bill:
            messagebox.showwarning("Warning", "No items in the bill!")
            return
        
        # Update stock in products
        for item in self.current_bill:
            product_name = item['name']
            if product_name in products:
                products[product_name]["quantity"] -= item['quantity']
        
        # Show final bill
        bill_details = f"=== FINAL BILL ===\n"
        bill_details += f"Total Items: {len(self.current_bill)}\n"
        bill_details += f"Total Amount: ₹{self.total_amount}\n"
        bill_details += f"\nThank you for shopping with us!"
        
        messagebox.showinfo("Bill Generated", bill_details)
        
        # Update product list display
        self.update_product_list()
        
        # Reset for next customer
        self.current_bill = []
        self.update_bill_display()
    
    def reset_all(self):
        self.current_bill = []
        self.update_bill_display()
        self.entry_product.delete(0, tk.END)
        self.entry_quantity.delete(0, tk.END)
        self.lbl_result.config(text="")
        messagebox.showinfo("Reset", "Bill reset successfully!")

# Main application
if __name__ == "__main__":
    root = tk.Tk()
    app = BillingSystem(root)
    root.mainloop()
