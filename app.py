import streamlit as st
import pandas as pd
from db import queries

st.title("📚 Library Management System")

menu = ["Add Book", "View Books", "Register Student", "Issue Book", "Return Book"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Book":
    st.subheader("Add New Book")
    title = st.text_input("Book Title")
    author = st.text_input("Author")
    quantity = st.number_input("Quantity", min_value=1, step=1)
    if st.button("Add Book"):
        if title and author:
            queries.add_book(title, author, quantity)
            st.success("✅ Book added successfully!")
        else:
            st.error("Please enter both title and author.")

elif choice == "View Books":
    st.subheader("All Books")
    books = queries.view_books()
    if books:
        df = pd.DataFrame(books, columns=["Book ID", "Title", "Author", "Quantity"])
        st.dataframe(df)
    else:
        st.info("No books found.")

elif choice == "Register Student":
    st.subheader("Register Student")
    name = st.text_input("Student Name")
    roll_no = st.text_input("Roll Number")
    if st.button("Register"):
        if name and roll_no:
            queries.register_student(name, roll_no)
            st.success("✅ Student registered successfully!")
        else:
            st.error("Please enter both name and roll number.")

elif choice == "Issue Book":
    st.subheader("Issue Book")
    student_id = st.number_input("Student ID", min_value=1, step=1)
    book_id = st.number_input("Book ID", min_value=1, step=1)
    if st.button("Issue"):
        success = queries.issue_book(student_id, book_id)
        if success:
            st.success("✅ Book issued successfully!")
        else:
            st.error("Book not available or invalid Book ID.")

elif choice == "Return Book":
    st.subheader("Return Book")
    issue_id = st.number_input("Issue ID", min_value=1, step=1)
    if st.button("Return"):
        success = queries.return_book(issue_id)
        if success:
            st.success("✅ Book returned successfully!")
        else:
            st.error("Invalid Issue ID.")