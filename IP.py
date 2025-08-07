import mysql.connector as sql
from prettytable import PrettyTable
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox

# Database connection setup
con = sql.connect(host='localhost', user='root', passwd='2005')
if con.is_connected():
    print("Phase 1")
c1 = con.cursor()
c1.execute("create database if not exists royal_66")
c1.execute("use royal_66")
c1.execute("create table if not exists vehicle_inventory(sno int primary key auto_increment, eng_no char(10), manuf varchar(25), model varchar(25), transmission varchar(9), fuel_type varchar(8), year int, color varchar(15), status varchar(12) default 'In Inventory');")
c1.execute("create table if not exists cost_sheet(sno int primary key auto_increment, eng_no char(10), manuf varchar(25), model varchar(25), buying_price int, modify_cost int default '0', selling_price int default '0');")
c1.execute("create table if not exists service_bookings(sno int primary key auto_increment, name varchar(50), contact varchar(15), vehicle_model varchar(25), service_date date, comments text);")

# Functions for each operation

def add_vehicle():
    def submit():
        eng_no = eng_no_entry.get()
        manuf = manuf_entry.get()
        model = model_entry.get()
        transmission = transmission_entry.get()
        fuel_type = fuel_type_entry.get()
        year = year_entry.get()
        color = color_entry.get()
        buying_price = buying_price_entry.get()

        c1.execute("INSERT INTO vehicle_inventory (eng_no, manuf, model, transmission, fuel_type, year, color) VALUES (%s, %s, %s, %s, %s, %s, %s)", 
                   (eng_no, manuf, model, transmission, fuel_type, year, color))
        c1.execute("INSERT INTO cost_sheet (eng_no, manuf, model, buying_price) VALUES (%s, %s, %s, %s)", 
                   (eng_no, manuf, model, buying_price))
        con.commit()
        messagebox.showinfo("Success", "Vehicle added successfully!")
        add_window.destroy()

    add_window = tk.Toplevel(root)
    add_window.title("Add New Vehicle")
    add_window.configure(bg='#f5f5f5')

    fields = ["Engine Number", "Manufacturer", "Model", "Transmission", "Fuel Type", "Year", "Color", "Buying Price"]
    entries = []

    for idx, field in enumerate(fields):
        label = ttk.Label(add_window, text=field + ":")
        label.grid(row=idx, column=0, padx=10, pady=5, sticky='e')
        entry = ttk.Entry(add_window)
        entry.grid(row=idx, column=1, padx=10, pady=5, sticky='w')
        entries.append(entry)

    eng_no_entry, manuf_entry, model_entry, transmission_entry, fuel_type_entry, year_entry, color_entry, buying_price_entry = entries

    submit_button = ttk.Button(add_window, text="Submit", command=submit)
    submit_button.grid(row=len(fields), column=0, columnspan=2, pady=10)

def remove_vehicle():
    def submit():
        serial_number = serial_number_entry.get()
        c1.execute("DELETE FROM vehicle_inventory WHERE sno=%s", (serial_number,))
        c1.execute("DELETE FROM cost_sheet WHERE sno=%s", (serial_number,))
        con.commit()
        messagebox.showinfo("Success", "Vehicle removed successfully!")
        remove_window.destroy()

    remove_window = tk.Toplevel(root)
    remove_window.title("Remove Vehicle")
    remove_window.configure(bg='#f5f5f5')

    ttk.Label(remove_window, text="Serial Number:").grid(row=0, column=0, padx=10, pady=5, sticky='e')
    serial_number_entry = ttk.Entry(remove_window)
    serial_number_entry.grid(row=0, column=1, padx=10, pady=5, sticky='w')

    submit_button = ttk.Button(remove_window, text="Submit", command=submit)
    submit_button.grid(row=1, column=0, columnspan=2, pady=10)

def view_vehicles():
    view_window = tk.Toplevel(root)
    view_window.title("View Vehicles")
    view_window.configure(bg='#f5f5f5')

    av = "select * from vehicle_inventory"
    c1.execute(av)
    data = c1.fetchall()

    columns = ("sno", "eng_no", "manuf", "model", "transmission", "fuel_type", "year", "color", "status")
    tree = ttk.Treeview(view_window, columns=columns, show='headings')

    for col in columns:
        tree.heading(col, text=col.capitalize())
        tree.column(col, minwidth=0, width=100, stretch=tk.NO)

    for row in data:
        tree.insert("", tk.END, values=row)

    tree.pack(expand=True, fill='both')

def change_modification():
    def submit():
        serial_number = serial_number_entry.get()
        modification_cost = modification_cost_entry.get()
        c1.execute("UPDATE cost_sheet SET modify_cost=%s WHERE sno=%s", (modification_cost, serial_number))
        con.commit()
        messagebox.showinfo("Success", "Modification details updated successfully!")
        modification_window.destroy()

    modification_window = tk.Toplevel(root)
    modification_window.title("Change Modification Details")
    modification_window.configure(bg='#f5f5f5')

    ttk.Label(modification_window, text="Serial Number:").grid(row=0, column=0, padx=10, pady=5, sticky='e')
    serial_number_entry = ttk.Entry(modification_window)
    serial_number_entry.grid(row=0, column=1, padx=10, pady=5, sticky='w')

    ttk.Label(modification_window, text="Modification Cost:").grid(row=1, column=0, padx=10, pady=5, sticky='e')
    modification_cost_entry = ttk.Entry(modification_window)
    modification_cost_entry.grid(row=1, column=1, padx=10, pady=5, sticky='w')

    submit_button = ttk.Button(modification_window, text="Submit", command=submit)
    submit_button.grid(row=2, column=0, columnspan=2, pady=10)

def sale_vehicle():
    def submit():
        serial_number = serial_number_entry.get()
        selling_price = selling_price_entry.get()
        c1.execute("UPDATE cost_sheet SET selling_price=%s WHERE sno=%s", (selling_price, serial_number))
        c1.execute("UPDATE vehicle_inventory SET status='Sold' WHERE sno=%s", (serial_number,))
        con.commit()
        messagebox.showinfo("Success", "Vehicle sold successfully!")
        sale_window.destroy()

    sale_window = tk.Toplevel(root)
    sale_window.title("Sale Vehicle")
    sale_window.configure(bg='#f5f5f5')

    ttk.Label(sale_window, text="Serial Number:").grid(row=0, column=0, padx=10, pady=5, sticky='e')
    serial_number_entry = ttk.Entry(sale_window)
    serial_number_entry.grid(row=0, column=1, padx=10, pady=5, sticky='w')

    ttk.Label(sale_window, text="Selling Price:").grid(row=1, column=0, padx=10, pady=5, sticky='e')
    selling_price_entry = ttk.Entry(sale_window)
    selling_price_entry.grid(row=1, column=1, padx=10, pady=5, sticky='w')

    submit_button = ttk.Button(sale_window, text="Submit", command=submit)
    submit_button.grid(row=2, column=0, columnspan=2, pady=10)

def book_service():
    def submit():
        name = name_entry.get()
        contact = contact_entry.get()
        vehicle_model = vehicle_model_entry.get()
        service_date = service_date_entry.get()
        comments = comments_entry.get("1.0", tk.END)

        c1.execute("INSERT INTO service_bookings (name, contact, vehicle_model, service_date, comments) VALUES (%s, %s, %s, %s, %s)", 
                   (name, contact, vehicle_model, service_date, comments))
        con.commit()
        messagebox.showinfo("Success", "Service booking added successfully!")
        booking_window.destroy()

    booking_window = tk.Toplevel(root)
    booking_window.title("Book Service")
    booking_window.configure(bg='#f5f5f5')

    fields = ["Name", "Contact", "Vehicle Model", "Service Date (YYYY-MM-DD)", "Comments"]
    entries = []

    for idx, field in enumerate(fields[:-1]):
        label = ttk.Label(booking_window, text=field + ":")
        label.grid(row=idx, column=0, padx=10, pady=5, sticky='e')
        entry = ttk.Entry(booking_window)
        entry.grid(row=idx, column=1, padx=10, pady=5, sticky='w')
        entries.append(entry)

    comments_label = ttk.Label(booking_window, text="Comments:")
    comments_label.grid(row=len(fields)-1, column=0, padx=10, pady=5, sticky='ne')
    comments_entry = tk.Text(booking_window, height=5, width=30)
    comments_entry.grid(row=len(fields)-1, column=1, padx=10, pady=5, sticky='w')

    name_entry, contact_entry, vehicle_model_entry, service_date_entry = entries

    submit_button = ttk.Button(booking_window, text="Submit", command=submit)
    submit_button.grid(row=len(fields), column=0, columnspan=2, pady=10)

def admin_panel():
    def submit():
        if passcode_entry.get() == '5522':
            admin_view_window = tk.Toplevel(root)
            admin_view_window.title("Admin Panel")
            admin_view_window.configure(bg='#f5f5f5')

            # Tabs for different views
            tab_control = ttk.Notebook(admin_view_window)

            vehicle_tab = ttk.Frame(tab_control)
            service_tab = ttk.Frame(tab_control)

            tab_control.add(vehicle_tab, text="Vehicles")
            tab_control.add(service_tab, text="Service Bookings")
            tab_control.pack(expand=True, fill='both')

            # Vehicle tab
            av = "select * from cost_sheet"
            c1.execute(av)
            data = c1.fetchall()

            columns = ("sno", "eng_no", "manuf", "model", "buying_price", "modify_cost", "selling_price")
            tree = ttk.Treeview(vehicle_tab, columns=columns, show='headings')

            for col in columns:
                tree.heading(col, text=col.capitalize())
                tree.column(col, minwidth=0, width=100, stretch=tk.NO)

            for row in data:
                tree.insert("", tk.END, values=row)

            tree.pack(expand=True, fill='both')

            # Service booking tab
            sb = "select * from service_bookings"
            c1.execute(sb)
            data = c1.fetchall()

            columns = ("sno", "name", "contact", "vehicle_model", "service_date", "comments")
            tree = ttk.Treeview(service_tab, columns=columns, show='headings')

            for col in columns:
                tree.heading(col, text=col.capitalize())
                tree.column(col, minwidth=0, width=100, stretch=tk.NO)

            for row in data:
                tree.insert("", tk.END, values=row)

            tree.pack(expand=True, fill='both')

        else:
            messagebox.showerror("Error", "Incorrect Passcode!")

    admin_window = tk.Toplevel(root)
    admin_window.title("Admin Panel")
    admin_window.configure(bg='#f5f5f5')

    ttk.Label(admin_window, text="Enter Passcode:").grid(row=0, column=0, padx=10, pady=5, sticky='e')
    passcode_entry = ttk.Entry(admin_window, show="*")
    passcode_entry.grid(row=0, column=1, padx=10, pady=5, sticky='w')

    submit_button = ttk.Button(admin_window, text="Submit", command=submit)
    submit_button.grid(row=1, column=0, columnspan=2, pady=10)

def show_statistics():
    x1 = "select manuf, sum(buying_price), sum(modify_cost), sum(selling_price) from cost_sheet group by manuf"
    c1.execute(x1)
    data = c1.fetchall()

    manufacturers = [row[0] for row in data]
    buying_prices = [row[1] for row in data]
    modification_costs = [row[2] for row in data]
    selling_prices = [row[3] for row in data]

    fig, ax = plt.subplots()
    bar_width = 0.2
    index = range(len(manufacturers))

    ax.bar(index, buying_prices, bar_width, label='Buying Price')
    ax.bar([i + bar_width for i in index], modification_costs, bar_width, label='Modification Cost')
    ax.bar([i + 2 * bar_width for i in index], selling_prices, bar_width, label='Selling Price')

    ax.set_xlabel('Manufacturer')
    ax.set_ylabel('Cost')
    ax.set_title('Cost statistics by Manufacturer')
    ax.set_xticks([i + bar_width for i in index])
    ax.set_xticklabels(manufacturers)
    ax.legend()

    plt.show()

def show_products():
    products_window = tk.Toplevel(root)
    products_window.title("Products")
    products_window.configure(bg='#f5f5f5')

    product_list_1 = PrettyTable(["Car body and Main", "Auxiliary Electrical System", "Miscellaneous autoparts"])
    product_list_1.align = "l"
    product_list_1.add_row(["1. Bonnet", "1. Radio and Multiplayer", "1. Air conditioning system"])
    product_list_1.add_row(["2. Bumper", "2. Camera", "2. Bearings"])
    product_list_1.add_row(["3. Spoiler", "3. Battery", "3. Fuel vapour hose"])
    product_list_1.add_row(["4. Fender", "4. Gauges and meters", "4. Air bag"])
    product_list_1.add_row(["5. Grille", "5. Ignition system", "5. Horn and trumpet horn"])

    product_list_2 = PrettyTable(["Interior", "Power-train and Chassis"])
    product_list_2.align = "l"
    product_list_2.add_row(["1. Floor components", "1. Braking system"])
    product_list_2.add_row(["2. Car seat", "2. Electrified powertrain"])
    product_list_2.add_row(["3. Dash Panels", "3. Engine components"])
    product_list_2.add_row(["4. Exo cage", "4. Engine cooling system"])
    product_list_2.add_row(["5. Trap", "5. Engine oil systems"])

    text_widget = tk.Text(products_window, wrap="none", font=("Courier", 10))
    text_widget.pack(expand=True, fill="both")

    text_widget.insert(tk.END, product_list_1.get_string() + "\n\n")
    text_widget.insert(tk.END, product_list_2.get_string())

    text_widget.config(state=tk.DISABLED)

def exit_application():
    con.close()
    root.destroy()

# Main GUI setup
root = tk.Tk()
root.title("ROYAL_66")
root.geometry("600x600")
root.configure(bg='#f5f5f5')

style = ttk.Style()
style.configure('TButton', font=('Arial', 12), padding=10)
style.configure('TLabel', font=('Arial', 12), padding=10, background='#f5f5f5')

main_frame = ttk.Frame(root, padding="20")
main_frame.pack(expand=True, fill='both')

ttk.Label(main_frame, text="Automobile Inventory Management System", font=('Arial', 18, 'bold')).pack(pady=20)
ttk.Button(main_frame, text="Add New Vehicle", command=add_vehicle).pack(pady=10)
ttk.Button(main_frame, text="Remove Vehicle", command=remove_vehicle).pack(pady=10)
ttk.Button(main_frame, text="View Vehicles", command=view_vehicles).pack(pady=10)
ttk.Button(main_frame, text="Change Modification Details", command=change_modification).pack(pady=10)
ttk.Button(main_frame, text="Sale Vehicle", command=sale_vehicle).pack(pady=10)
ttk.Button(main_frame, text="Book Service", command=book_service).pack(pady=10)
ttk.Button(main_frame, text="Admin Panel", command=admin_panel).pack(pady=10)
ttk.Button(main_frame, text="Previous Statistics", command=show_statistics).pack(pady=10)
ttk.Button(main_frame, text="Products", command=show_products).pack(pady=10)
ttk.Button(main_frame, text="Exit", command=exit_application).pack(pady=10)

root.mainloop()