import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
from streamlit import columns

def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",   
            database="data_management_form"   
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Connection Error", f"Failed to connect: {err}")
        return None
def insert_record():
    Name = entry_Name.get()
    age = entry_age.get()
    email = entry_email.get()
    course = entry_course.get()

    if not Name or not age or not email or not course:
        messagebox.showwarning("Validation Error", "All fields must be filled!")
        return
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO details (Name, Age, Email, Course) VALUES (%s, %s, %s, %s)",
                           (Name, age, email, course))
            conn.commit()
            messagebox.showinfo("Success", "Record inserted successfully!")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")
        finally:
            conn.close()
def fetch_records():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM details")
        records = cursor.fetchall()
        conn.close()

        for row in tree.get_children():
            tree.delete(row)

        for row in records:
            tree.insert("", tk.END, values=row)

def update_record():
    Name = entry_Name.get()
    age = entry_age.get()
    email = entry_email.get()
    course = entry_course.get()

    if not Name:
        messagebox.showwarning("Validation Error", "Name required for update!")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("""UPDATE details 
                              SET age=%s, email=%s, course=%s 
                              WHERE Name=%s""",
                           (age, email, course, Name))
            conn.commit()
            messagebox.showinfo("Success", "Record updated successfully!")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")
        finally:
            conn.close()
def delete_record():
    Name = entry_Name.get()
    if not Name:
        messagebox.showwarning("Validation Error", "Name required for delete!")
        return
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM details WHERE name=%s", (Name,))
            conn.commit()
            messagebox.showinfo("Success", "Record deleted successfully!")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")
        finally:
            conn.close()
root = tk.Tk()
root.title("The Data Management Form")
tk.Label(root, text="Name").grid(row=0, column=0, padx=15, pady=10)
entry_Name = tk.Entry(root)
entry_Name.grid(row=0, column=1, padx=15, pady=10)
tk.Label(root, text="Age").grid(row=1, column=0, padx=15, pady=10)
entry_age = tk.Entry(root)
entry_age.grid(row=1, column=1, padx=15, pady=10)
tk.Label(root, text="Email").grid(row=2, column=0, padx=15, pady=10)
entry_email = tk.Entry(root)
entry_email.grid(row=2, column=1, padx=15, pady=10)
tk.Label(root, text="course").grid(row=3, column=0, padx=15, pady=10)
entry_course = tk.Entry(root)
entry_course.grid(row=3, column=1, padx=15, pady=10)
btn_frame = tk.Frame(root, bg="#e6f2ff")
btn_frame.grid(row=4, column=0, columnspan=2, pady=15)
tk.Button(btn_frame, text="Insert Record",width=14,bg="#d36816",fg="white", command=insert_record).grid(row=4, column=0, pady=10)
tk.Button(btn_frame, text="Fetch Records",width=14,bg="#e9beaf",fg="white", command=fetch_records).grid (row=4, column=1, pady=10)
tk.Button(btn_frame, text="Update Record",width=14,bg="#cadff4",fg="white", command=update_record).grid  (row=5, column=0, pady=10)
tk.Button(btn_frame, text="Delete Record",width=14,bg="#e3d2d2",fg="white", command=delete_record).grid  (row=5, column=1, pady=10)
output_text = tk.Text(root, width=50, height=10)
output_text.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
    
tk.Label(root,text="created by 📔Mwangi Jane").grid(row=7, column=0, columnspan=2, pady=10)

def run_crud():
 from tkinter import ttk

columns = ("Name", "Age", "Email", "Course")

tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.grid(row=6, column=0, columnspan=2, padx=10, pady=10)


root.mainloop()