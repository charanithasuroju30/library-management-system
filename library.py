import tkinter as tk
from tkinter import messagebox, ttk
import os


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def to_string(self):
        return f"{self.book_id},{self.title},{self.author}\n"


class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("700x500")
        self.root.configure(bg="lightblue")

        self.file_name = "books.txt"

        title = tk.Label(
            root,
            text="Library Management System",
            font=("Arial", 20, "bold"),
            bg="lightblue",
            fg="darkblue"
        )
        title.pack(pady=10)

        # Frame for input fields
        frame = tk.Frame(root, bg="lightblue")
        frame.pack(pady=20)

        tk.Label(frame, text="Book ID", font=("Arial", 12), bg="lightblue").grid(row=0, column=0, padx=10, pady=10)
        self.book_id_entry = tk.Entry(frame, width=30)
        self.book_id_entry.grid(row=0, column=1)

        tk.Label(frame, text="Book Title", font=("Arial", 12), bg="lightblue").grid(row=1, column=0, padx=10, pady=10)
        self.title_entry = tk.Entry(frame, width=30)
        self.title_entry.grid(row=1, column=1)

        tk.Label(frame, text="Author Name", font=("Arial", 12), bg="lightblue").grid(row=2, column=0, padx=10, pady=10)
        self.author_entry = tk.Entry(frame, width=30)
        self.author_entry.grid(row=2, column=1)

        # Buttons
        button_frame = tk.Frame(root, bg="lightblue")
        button_frame.pack(pady=10)

        add_btn = tk.Button(button_frame, text="Add Book", width=15, bg="green", fg="white", command=self.add_book)
        add_btn.grid(row=0, column=0, padx=10)

        view_btn = tk.Button(button_frame, text="View Books", width=15, bg="blue", fg="white", command=self.view_books)
        view_btn.grid(row=0, column=1, padx=10)

        search_btn = tk.Button(button_frame, text="Search Book", width=15, bg="orange", fg="white", command=self.search_book)
        search_btn.grid(row=0, column=2, padx=10)

        delete_btn = tk.Button(button_frame, text="Delete Book", width=15, bg="red", fg="white", command=self.delete_book)
        delete_btn.grid(row=0, column=3, padx=10)

        # Table for displaying books
        self.tree = ttk.Treeview(root, columns=("ID", "Title", "Author"), show="headings")
        self.tree.heading("ID", text="Book ID")
        self.tree.heading("Title", text="Book Title")
        self.tree.heading("Author", text="Author")

        self.tree.column("ID", width=100)
        self.tree.column("Title", width=250)
        self.tree.column("Author", width=200)

        self.tree.pack(pady=20, fill=tk.BOTH, expand=True)

        self.view_books()

    # Function to add book
    def add_book(self):
        book_id = self.book_id_entry.get()
        title = self.title_entry.get()
        author = self.author_entry.get()

        if book_id == "" or title == "" or author == "":
            messagebox.showerror("Error", "All fields are required")
            return

        book = Book(book_id, title, author)

        with open(self.file_name, "a") as file:
            file.write(book.to_string())

        messagebox.showinfo("Success", "Book Added Successfully")

        self.clear_fields()
        self.view_books()

    # Function to display books
    def view_books(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        if not os.path.exists(self.file_name):
            return

        with open(self.file_name, "r") as file:
            books = file.readlines()

            for book in books:
                data = book.strip().split(",")
                if len(data) == 3:
                    self.tree.insert("", tk.END, values=(data[0], data[1], data[2]))

    # Function to search book
    def search_book(self):
        search_id = self.book_id_entry.get()

        if search_id == "":
            messagebox.showerror("Error", "Enter Book ID to Search")
            return

        found = False

        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                books = file.readlines()

                for book in books:
                    data = book.strip().split(",")

                    if data[0] == search_id:
                        found = True
                        messagebox.showinfo(
                            "Book Found",
                            f"Book ID: {data[0]}\nTitle: {data[1]}\nAuthor: {data[2]}"
                        )
                        break

        if not found:
            messagebox.showerror("Not Found", "Book Not Found")

    # Function to delete book
    def delete_book(self):
        delete_id = self.book_id_entry.get()

        if delete_id == "":
            messagebox.showerror("Error", "Enter Book ID to Delete")
            return

        if not os.path.exists(self.file_name):
            messagebox.showerror("Error", "No Books Available")
            return

        updated_books = []
        found = False

        with open(self.file_name, "r") as file:
            books = file.readlines()

            for book in books:
                data = book.strip().split(",")

                if data[0] != delete_id:
                    updated_books.append(book)
                else:
                    found = True

        with open(self.file_name, "w") as file:
            file.writelines(updated_books)

        if found:
            messagebox.showinfo("Success", "Book Deleted Successfully")
        else:
            messagebox.showerror("Not Found", "Book ID Not Found")

        self.clear_fields()
        self.view_books()

    # Function to clear entry fields
    def clear_fields(self):
        self.book_id_entry.delete(0, tk.END)
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)


# Main Program
if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryManagementSystem(root)
    root.mainloop()