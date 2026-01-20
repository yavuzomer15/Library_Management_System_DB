import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk 

# --- Settings ---
ctk.set_appearance_mode("Dark")  
ctk.set_default_color_theme("blue") 

# --- BACKEND (Database Manager) ---
class DatabaseManager:
    def __init__(self, db_file):
        self.db_file = db_file

    def run_query(self, query, parameters=()):
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(query, parameters)
                conn.commit()
                return True, "Operation Successful"
            except Exception as e:
                return False, f"Error: {e}"

    def fetch_data(self, query, parameters=()):
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            cursor.execute(query, parameters)
            return cursor.fetchall()

# --- FRONTEND (Modern Interface) ---
class ModernLMSApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Settings
        self.title("Library Management System | Pro")
        self.geometry("1100x700")
        self.db = DatabaseManager("LMS.db")

        # Grid Layout (1x2) -> Left Sidebar, Right Content
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- 1. LEFT SIDEBAR ---
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="📚 LMS Panel", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.btn_books = ctk.CTkButton(self.sidebar_frame, text="Book Operations", command=self.show_books_frame)
        self.btn_books.grid(row=1, column=0, padx=20, pady=10)
        
        self.btn_members = ctk.CTkButton(self.sidebar_frame, text="Members (Soon)", state="disabled", fg_color="transparent", border_width=2)
        self.btn_members.grid(row=2, column=0, padx=20, pady=10)

        self.appearance_mode_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["Dark", "Light", "System"],
                                                                       command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=6, column=0, padx=20, pady=(10, 20))

        # --- 2. RIGHT MAIN AREA ---
        self.main_frame = ctk.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.setup_book_ui()

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def show_books_frame(self):
        pass 

    def setup_book_ui(self):
        # --- HEADER (Title & SEARCH) ---
        self.header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.header_frame.pack(fill="x", padx=15, pady=10)

        # Title (Left)
        ctk.CTkLabel(self.header_frame, text="Book Management", font=("Arial", 24, "bold")).pack(side="left")

        # Search Area (Right)
        self.search_entry = ctk.CTkEntry(self.header_frame, placeholder_text="Search by Title or ISBN", width=200)
        self.search_entry.pack(side="left", padx=(50, 10)) # Gap from title

        self.btn_search = ctk.CTkButton(self.header_frame, text="Search", width=80, command=self.search_book)
        self.btn_search.pack(side="left", padx=5)

        self.btn_show_all = ctk.CTkButton(self.header_frame, text="Show All", width=80, fg_color="gray", command=self.load_books)
        self.btn_show_all.pack(side="left", padx=5)

        # --- INPUT FORM ---
        self.form_frame = ctk.CTkFrame(self.main_frame)
        self.form_frame.pack(fill="x", padx=15, pady=10)

        # Row 1
        self.entry_isbn = ctk.CTkEntry(self.form_frame, placeholder_text="ISBN")
        self.entry_isbn.grid(row=0, column=0, padx=10, pady=10)

        self.entry_title = ctk.CTkEntry(self.form_frame, placeholder_text="Book Title")
        self.entry_title.grid(row=0, column=1, padx=10, pady=10)

        self.entry_year = ctk.CTkEntry(self.form_frame, placeholder_text="Publication Year")
        self.entry_year.grid(row=0, column=2, padx=10, pady=10)

        self.combo_stock = ctk.CTkComboBox(self.form_frame, values=["Available", "Borrowed", "Lost"])
        self.combo_stock.grid(row=0, column=3, padx=10, pady=10)

        # Row 2
        self.entry_author = ctk.CTkEntry(self.form_frame, placeholder_text="Author ID")
        self.entry_author.grid(row=1, column=0, padx=10, pady=10)

        self.entry_pub = ctk.CTkEntry(self.form_frame, placeholder_text="Publisher ID")
        self.entry_pub.grid(row=1, column=1, padx=10, pady=10)

        self.entry_cat = ctk.CTkEntry(self.form_frame, placeholder_text="Category ID")
        self.entry_cat.grid(row=1, column=2, padx=10, pady=10)

        # Buttons
        self.btn_add = ctk.CTkButton(self.form_frame, text="ADD", fg_color="#2CC985", hover_color="#229A66", command=self.add_book)
        self.btn_add.grid(row=1, column=3, padx=10, pady=10)

        self.btn_update = ctk.CTkButton(self.form_frame, text="UPDATE", fg_color="#F4A261", hover_color="#D68C52", command=self.update_book)
        self.btn_update.grid(row=2, column=3, padx=10, pady=10)

        self.btn_delete = ctk.CTkButton(self.form_frame, text="DELETE", fg_color="#E76F51", hover_color="#C0583E", command=self.delete_book)
        self.btn_delete.grid(row=2, column=2, padx=10, pady=10)
        
        self.btn_clear = ctk.CTkButton(self.form_frame, text="Clear Inputs", fg_color="gray", command=self.clear_inputs)
        self.btn_clear.grid(row=2, column=0, padx=10, pady=10)

        # --- TABLE (Treeview) ---
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", 
                             background="#2b2b2b", 
                             foreground="white", 
                             fieldbackground="#2b2b2b", 
                             rowheight=30)
        self.style.map('Treeview', background=[('selected', '#1f538d')])
        
        self.tree = ttk.Treeview(self.main_frame, columns=("ISBN", "Title", "Year", "Stock", "Author", "Publisher", "Category"), show="headings")
        
        headers = ["ISBN", "Title", "Year", "Status", "Author ID", "Pub. ID", "Cat. ID"]
        col_widths = [80, 200, 60, 80, 60, 60, 60]
        
        for i, col in enumerate(self.tree["columns"]):
            self.tree.heading(col, text=headers[i])
            self.tree.column(col, width=col_widths[i])

        self.tree.pack(fill="both", expand=True, padx=15, pady=15)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        
        self.load_books()

    # --- FUNCTIONS ---
    
    def search_book(self):
        """Filters the treeview based on ISBN or Title"""
        search_term = self.search_entry.get()
        if not search_term:
            messagebox.showwarning("Warning", "Please enter a search term.")
            return
            
        # SQL LIKE query for flexible search
        query = """
            SELECT ISBN, Title, Publication_year, Stock_status, Author_ID, Publisher_ID, Category_ID 
            FROM Book 
            WHERE Title LIKE ? OR ISBN LIKE ?
        """
        wildcard_term = f"%{search_term}%"
        rows = self.db.fetch_data(query, (wildcard_term, wildcard_term))
        
        # Update Table
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in rows:
            self.tree.insert("", "end", values=row)

    def load_books(self):
        """Loads all books and clears the search box"""
        self.search_entry.delete(0, "end") # Clear search box
        for row in self.tree.get_children():
            self.tree.delete(row)
        rows = self.db.fetch_data("SELECT ISBN, Title, Publication_year, Stock_status, Author_ID, Publisher_ID, Category_ID FROM Book")
        for row in rows:
            self.tree.insert("", "end", values=row)

    def add_book(self):
        try:
            query = "INSERT INTO Book VALUES (?, ?, ?, ?, ?, ?, ?)"
            params = (self.entry_isbn.get(), self.entry_title.get(), self.entry_year.get(),
                      self.combo_stock.get(), self.entry_author.get(), self.entry_pub.get(), self.entry_cat.get())
            success, msg = self.db.run_query(query, params)
            if success:
                self.load_books()
                self.clear_inputs()
                messagebox.showinfo("Success", "Record Added Successfully")
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_book(self):
        if not self.entry_isbn.get():
             messagebox.showwarning("Warning", "Please select a book to update.")
             return
             
        confirm = messagebox.askyesno("Update", "Do you want to update the selected record?")
        if confirm:
            query = """UPDATE Book SET Title=?, Publication_year=?, Stock_status=?, Author_ID=?, Publisher_ID=?, Category_ID=? WHERE ISBN=?"""
            params = (self.entry_title.get(), self.entry_year.get(), self.combo_stock.get(),
                      self.entry_author.get(), self.entry_pub.get(), self.entry_cat.get(), self.entry_isbn.get())
            success, msg = self.db.run_query(query, params)
            if success:
                self.load_books()
                messagebox.showinfo("Success", "Record Updated Successfully")

    def delete_book(self):
        if not self.entry_isbn.get():
             messagebox.showwarning("Warning", "Please select a book to delete.")
             return

        confirm = messagebox.askyesno("Delete", "Are you sure you want to delete the selected book?")
        if confirm:
            query = "DELETE FROM Book WHERE ISBN=?"
            success, msg = self.db.run_query(query, (self.entry_isbn.get(),))
            if success:
                self.load_books()
                self.clear_inputs()

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected)['values']
            self.clear_inputs()
            self.entry_isbn.insert(0, values[0])
            self.entry_title.insert(0, values[1])
            self.entry_year.insert(0, values[2])
            self.combo_stock.set(values[3])
            self.entry_author.insert(0, values[4])
            self.entry_pub.insert(0, values[5])
            self.entry_cat.insert(0, values[6])

    def clear_inputs(self):
        self.entry_isbn.delete(0, "end")
        self.entry_title.delete(0, "end")
        self.entry_year.delete(0, "end")
        self.entry_author.delete(0, "end")
        self.entry_pub.delete(0, "end")
        self.entry_cat.delete(0, "end")
        self.combo_stock.set("Available")

if __name__ == "__main__":
    app = ModernLMSApp()
    app.mainloop()