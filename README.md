This project is a Food Management System developed using Python and MySQL. It is designed to manage food orders, customer details, employee information, and food inventory in a restaurant or food service business. The system uses a menu-driven interface where users can add, view, and manage records efficiently.
Main Features
Database Creation
Creates a MySQL database named food1.
Automatically creates tables for Employees, Customers, Food Items, Orders, and Fees.
Employee Management
Stores employee details such as ID, name, gender, age, phone number, and password.
Helps maintain employee records in the database.
Customer Management
Records customer information including name, phone number, payment method, payment status, email, order ID, and date.
Enables easy tracking of customer orders.
Food Management
Stores food item details such as food ID, food name, size, and price.
Acts as a digital menu database.
Order Processing
Allows customers to place food orders.
Stores customer ID, employee ID, food ID, quantity ordered, and total price.
Maintains a complete order history.
Search and View Records
Users can search and display employee, customer, food, and order details.
Retrieves information directly from the database using SQL queries.
Technologies Used
Python – Application logic and user interaction.
MySQL – Database management and data storage.
MySQL Connector – Connects Python with MySQL.
Working Flow
Connect to MySQL database.
Create required tables if they do not exist.
Display a menu with different options.
Accept user input for employees, customers, food items, or orders.
Store data in MySQL tables.
Retrieve and display records when requested.
Commit changes and close the database connection.
Applications
Restaurants
Cafeterias
Food delivery businesses
Small hotel management systems
Conclusion

This project provides a simple and efficient way to manage restaurant operations digitally. By integrating Python with MySQL, it automates record keeping, order management, and data retrieval, reducing manual work and improving accuracy.
