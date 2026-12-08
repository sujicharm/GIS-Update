import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

# ---------------- WINDOW SETUP ---------------- #
window = tk.Tk()
window.title("Granite Information System")
window.geometry("1000x700")
window.configure(bg="#333333")

# ---------------- DATABASE SETUP ---------------- #
conn = sqlite3.connect("granites.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS granites(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    price REAL,
    height REAL,
    weight REAL,
    color TEXT,
    stock INTEGER
)
""")
conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    granite_id INTEGER,
    customer_name TEXT,
    status TEXT,
    FOREIGN KEY(granite_id) REFERENCES granites(id)
)
""")
conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    customer_name TEXT,
    feedback_text TEXT,
    rating INTEGER,
    feedback_date TEXT
)
""")
conn.commit()

# ---------------- LOGIN FRAME ---------------- #
login_frame = tk.Frame(window, bg="#333333")
login_label = tk.Label(login_frame, text="Login", bg="#333333", fg="#FF3399", font=("Arial",20), pady=30)
Name_label = tk.Label(login_frame, text="Name", bg="#333333", fg="white", font=("Arial",16))
password_label = tk.Label(login_frame, text="Password", bg="#333333", fg="white", font=("Arial",16))
Name_entry = tk.Entry(login_frame, font=("Arial",16))
password_entry = tk.Entry(login_frame, show="*", font=("Arial",16))
login_button = tk.Button(login_frame, text="Login", bg="#FF3399", fg="white", font=("Arial",16))

login_label.grid(row=0,column=0,columnspan=2, sticky="news")
Name_label.grid(row=1,column=0)
Name_entry.grid(row=1,column=1, pady=20)
password_label.grid(row=2,column=0)
password_entry.grid(row=2,column=1, pady=20)
login_button.grid(row=3,column=0,columnspan=2, pady=30)
login_frame.pack(expand=True)

# ---------------- DASHBOARD FRAME ---------------- #
dashboard_frame = tk.Frame(window, bg="#222222")

# Dashboard header with search bar
header_frame = tk.Frame(dashboard_frame, bg="#222222")
header_frame.pack(fill="x", pady=10)

dashboard_label = tk.Label(header_frame, text="Dashboard", bg="#222222", fg="#FF3399", font=("Arial",24))
dashboard_label.pack(side="left", padx=20)

# Search bar in dashboard
search_frame = tk.Frame(header_frame, bg="#222222")
search_frame.pack(side="right", padx=20)

search_entry = tk.Entry(search_frame, font=("Arial",12), width=20)
search_entry.pack(side="left", padx=5)
search_entry.insert(0, "Search...")

def on_search_click(event):
    if search_entry.get() == "Search...":
        search_entry.delete(0, tk.END)

search_entry.bind("<FocusIn>", on_search_click)

def perform_search():
    search_term = search_entry.get()
    if search_term and search_term != "Search...":
        messagebox.showinfo("Search", f"Searching for: {search_term}")

search_button = tk.Button(search_frame, text="🔍", bg="#FF3399", fg="white", 
                         font=("Arial",12), command=perform_search, width=3)
search_button.pack(side="left")

buttons = ["Manage Orders","Payments","Inventory","Payment History","Database Details","Add Granites"]

logout_button = tk.Button(dashboard_frame, text="Logout", bg="#FF3399", fg="white", font=("Arial",10))

footer_label = tk.Label(dashboard_frame, text="Exported Granites at your Doorsteps", 
                       fg="#FF3399", bg="#222222", font=("Arial",16))
footer_label.pack(side="bottom", pady=10)

# Feedback button in top right corner
feedback_button = tk.Button(header_frame, text="Feedback", bg="#FF3399", fg="white", 
                           font=("Arial",10))
feedback_button.pack(side="right", padx=10)

# ---------------- INVENTORY SYSTEM  ---------------- #
def show_inventory():
    # Create inventory window
    inventory_window = tk.Toplevel(window)
    inventory_window.title("Inventory Management")
    inventory_window.geometry("900x600")
    inventory_window.configure(bg="white")
    
    # Title
    tk.Label(inventory_window, text="Inventory Management", bg="white", fg="black", 
            font=("Arial",20, "bold")).pack(pady=10)
    
    # Search and filter frame
    filter_frame = tk.Frame(inventory_window, bg="white")
    filter_frame.pack(pady=10, fill="x", padx=20)
    
    tk.Label(filter_frame, text="Filter by Color:", bg="white", fg="black", font=("Arial",12)).pack(side="left")
    color_var = tk.StringVar(value="All")
    color_menu = ttk.Combobox(filter_frame, textvariable=color_var, 
                             values=["All", "Black", "White", "Gray", "Red", "Blue", "Green", "Yellow"], 
                             state="readonly", width=15)
    color_menu.pack(side="left", padx=10)
    
    def apply_filter():
        color = color_var.get()
        
        if color == "All":
            cursor.execute("SELECT * FROM granites")
        else:
            cursor.execute("SELECT * FROM granites WHERE color=?", (color,))
        
        granites = cursor.fetchall()
        
        # Clear existing table
        for widget in inventory_table_frame.winfo_children():
            widget.destroy()
        
        # Create table headers
        headers = ["ID", "Type", "Price", "Height", "Weight", "Color", "Stock"]
        for i, header in enumerate(headers):
            tk.Label(inventory_table_frame, text=header, bg="white", fg="black", 
                    font=("Arial",12, "bold"), relief="solid", width=15).grid(row=0, column=i, sticky="nsew")
        
        # Populate table
        for row_idx, granite in enumerate(granites, 1):
            for col_idx, value in enumerate(granite):
                tk.Label(inventory_table_frame, text=value, bg="white", fg="black", 
                        font=("Arial",10), relief="solid", width=15).grid(row=row_idx, column=col_idx, sticky="nsew")
    
    tk.Button(filter_frame, text="Apply Filter", bg="#FF3399", fg="white", 
             font=("Arial",10), command=apply_filter).pack(side="left", padx=10)
    
    # Inventory table frame
    inventory_table_frame = tk.Frame(inventory_window, bg="white")
    inventory_table_frame.pack(pady=10, fill="both", expand=True, padx=20)
    
    # Initial table population
    apply_filter()

# ---------------- FEEDBACK SYSTEM ---------------- #
def show_feedback():
    feedback_window = tk.Toplevel(window)
    feedback_window.title("Customer Feedback")
    feedback_window.geometry("600x500")
    feedback_window.configure(bg="white")
    
    # Title
    tk.Label(feedback_window, text="Customer Feedback", bg="white", fg="black", 
            font=("Arial",20, "bold")).pack(pady=10)
    
    # Feedback form frame
    form_frame = tk.Frame(feedback_window, bg="white")
    form_frame.pack(pady=10, fill="x", padx=20)
    
    # Order ID
    tk.Label(form_frame, text="Order ID:", bg="white", fg="black", font=("Arial",12)).grid(row=0, column=0, sticky="w", pady=5)
    order_id_entry = tk.Entry(form_frame, font=("Arial",12), width=20)
    order_id_entry.grid(row=0, column=1, pady=5, padx=10)
    
    # Customer Name
    tk.Label(form_frame, text="Your Name:", bg="white", fg="black", font=("Arial",12)).grid(row=1, column=0, sticky="w", pady=5)
    customer_name_entry = tk.Entry(form_frame, font=("Arial",12), width=20)
    customer_name_entry.grid(row=1, column=1, pady=5, padx=10)
    
    # Rating
    tk.Label(form_frame, text="Rating (1-5):", bg="white", fg="black", font=("Arial",12)).grid(row=2, column=0, sticky="w", pady=5)
    rating_var = tk.StringVar(value="5")
    rating_combobox = ttk.Combobox(form_frame, textvariable=rating_var, 
                                  values=["1", "2", "3", "4", "5"], state="readonly", width=5)
    rating_combobox.grid(row=2, column=1, pady=5, padx=10, sticky="w")
    
    # Feedback Text
    tk.Label(form_frame, text="Feedback:", bg="white", fg="black", font=("Arial",12)).grid(row=3, column=0, sticky="nw", pady=5)
    feedback_text = tk.Text(form_frame, font=("Arial",12), width=40, height=5)
    feedback_text.grid(row=3, column=1, pady=5, padx=10)
    
    def submit_feedback():
        order_id = order_id_entry.get()
        customer_name = customer_name_entry.get()
        rating = rating_var.get()
        feedback = feedback_text.get("1.0", tk.END).strip()
        
        if not all([order_id, customer_name, feedback]):
            messagebox.showwarning("Warning", "Please fill all fields!")
            return
        
        try:
            cursor.execute("""
                INSERT INTO feedback (order_id, customer_name, feedback_text, rating, feedback_date)
                VALUES (?, ?, ?, ?, datetime('now'))
            """, (order_id, customer_name, feedback, rating))
            conn.commit()
            messagebox.showinfo("Success", "Feedback submitted successfully!")
            feedback_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to submit feedback: {str(e)}")
    
    # Submit button
    tk.Button(feedback_window, text="Submit Feedback", bg="#FF3399", fg="white", 
             font=("Arial",12), command=submit_feedback).pack(pady=10)
    
    # View existing feedback
    view_feedback_button = tk.Button(feedback_window, text="View All Feedback", bg="#4CAF50", fg="white",
                                   font=("Arial",12), command=view_all_feedback)
    view_feedback_button.pack(pady=5)

def view_all_feedback():
    feedback_view_window = tk.Toplevel(window)
    feedback_view_window.title("All Feedback")
    feedback_view_window.geometry("700x400")
    feedback_view_window.configure(bg="white")
    
    tk.Label(feedback_view_window, text="All Customer Feedback", bg="white", fg="black",
            font=("Arial",16, "bold")).pack(pady=10)
    
    # Create treeview for feedback
    feedback_tree = ttk.Treeview(feedback_view_window, columns=("ID", "OrderID", "Customer", "Rating", "Date"), show="headings")
    feedback_tree.heading("ID", text="ID")
    feedback_tree.heading("OrderID", text="Order ID")
    feedback_tree.heading("Customer", text="Customer Name")
    feedback_tree.heading("Rating", text="Rating")
    feedback_tree.heading("Date", text="Date")
    
    feedback_tree.column("ID", width=50)
    feedback_tree.column("OrderID", width=80)
    feedback_tree.column("Customer", width=120)
    feedback_tree.column("Rating", width=60)
    feedback_tree.column("Date", width=100)
    
    # Fetch and display feedback
    cursor.execute("SELECT * FROM feedback ORDER BY id DESC")
    feedbacks = cursor.fetchall()
    
    for feedback in feedbacks:
        feedback_tree.insert("", "end", values=feedback)
    
    feedback_tree.pack(fill="both", expand=True, padx=20, pady=10)

# ---------------- EXISTING DASHBOARD METHODS ---------------- #
def manage_orders():
    top = tk.Toplevel(dashboard_frame)
    top.title("Manage Orders")
    top.geometry("600x400")
    tk.Label(top, text="Manage Orders", font=("Arial",16)).pack(pady=10)
    orders_tree = ttk.Treeview(top, columns=("ID","Granite","Customer","Status"), show="headings")
    orders_tree.heading("ID", text="Order ID")
    orders_tree.heading("Granite", text="Granite Type")
    orders_tree.heading("Customer", text="Customer Name")
    orders_tree.heading("Status", text="Status")
    orders_tree.pack(expand=True, fill="both")
    orders_tree.delete(*orders_tree.get_children())
    cursor.execute("SELECT orders.order_id, granites.type, orders.customer_name, orders.status FROM orders JOIN granites ON orders.granite_id = granites.id")
    for row in cursor.fetchall():
        orders_tree.insert("", "end", values=row)

def payments():
    top = tk.Toplevel(dashboard_frame)
    top.title("Payments")
    top.geometry("500x400")
    tk.Label(top, text="Payments (Pending/Confirmed)", font=("Arial",16)).pack(pady=10)
    cursor.execute("SELECT order_id, customer_name, status FROM orders")
    orders = cursor.fetchall()
    text = "\n".join([f"Order ID: {o[0]} | Customer: {o[1]} | Status: {o[2]}" for o in orders]) or "No orders yet."
    tk.Label(top, text=text, justify="left", font=("Arial",12)).pack(padx=10)

def payment_history():
    top = tk.Toplevel(dashboard_frame)
    top.title("Payment History")
    top.geometry("500x400")
    tk.Label(top, text="Payment History", font=("Arial",16)).pack(pady=10)
    cursor.execute("SELECT order_id, customer_name, status FROM orders WHERE status='Confirmed'")
    orders = cursor.fetchall()
    text = "\n".join([f"Order ID: {o[0]} | Customer: {o[1]}" for o in orders]) or "No confirmed payments."
    tk.Label(top, text=text, justify="left", font=("Arial",12)).pack(padx=10)

def database_details():
    top = tk.Toplevel(dashboard_frame)
    top.title("Database Details")
    top.geometry("500x400")
    tk.Label(top, text="Granite Table Details", font=("Arial",16)).pack(pady=10)
    cursor.execute("SELECT * FROM granites")
    granites = cursor.fetchall()
    text = "\n".join([f"ID:{g[0]} | Type:{g[1]} | Stock:{g[6]}" for g in granites]) or "No granites yet."
    tk.Label(top, text=text, justify="left", font=("Arial",12)).pack(padx=10)
    
def add_granites():
    top = tk.Toplevel(dashboard_frame)
    top.title("Add / Update Granite")
    top.geometry("500x500")
    tk.Label(top, text="Add / Update Granite", font=("Arial",16)).pack(pady=10)

    entries = {}
    fields = ["Type","Price","Height","Weight","Color","Stock"]
    for field in fields:
        tk.Label(top, text=field, font=("Arial",12), fg="black", bg="white").pack(pady=2)
        e = tk.Entry(top, font=("Arial",12))
        e.pack(pady=2)
        entries[field] = e

    def save_granite():
        try:
            # Ensure no field is empty
            for f in fields:
                if entries[f].get().strip() == "":
                    messagebox.showwarning("Input Error", f"{f} cannot be empty!")
                    return
            
            # Convert numeric fields
            type_ = entries["Type"].get()
            price = float(entries["Price"].get())
            height = float(entries["Height"].get())
            weight = float(entries["Weight"].get())
            color = entries["Color"].get()
            stock = int(entries["Stock"].get())

            # Insert into database
            cursor.execute(
                "INSERT INTO granites(type,price,height,weight,color,stock) VALUES(?,?,?,?,?,?)",
                (type_, price, height, weight, color, stock)
            )
            conn.commit()
            messagebox.showinfo("Success", "Granite added successfully!")
            top.destroy()

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for Price, Height, Weight, and Stock.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(top, text="Save Granite", bg="#FF3399", fg="white", font=("Arial",12), command=save_granite).pack(pady=20)

# ---------------- LOGIC ---------------- #

# Connect buttons to methods
button_commands = [manage_orders, payments, show_inventory, payment_history, database_details, add_granites]
for text, cmd in zip(buttons, button_commands):
    tk.Button(dashboard_frame, text=text, width=20, height=1, bg="#FFFFFF", fg="black", font=("Arial",14), command=cmd).pack(pady=10)

# Pack logout button
logout_button.pack(side="right", anchor="se", padx=20, pady=20)

# Connect feedback button
feedback_button.config(command=show_feedback)

# Show dashboard after login
def show_dashboard():
    login_frame.pack_forget()
    dashboard_frame.pack(expand=True, fill="both")

def back_to_login():
    dashboard_frame.pack_forget()
    Name_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    login_frame.pack(expand=True)

login_button.config(command=show_dashboard)
logout_button.config(command=back_to_login)

window.mainloop()