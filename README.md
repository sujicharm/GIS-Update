# GIS-Update
Granite Information System

# Granite Information System

A desktop-based Granite Information System developed using **Python, Tkinter, and SQLite** to manage granite inventory, customer orders, payments, and customer feedback.

## Project Overview

The Granite Information System simplifies the management of granite business operations through a user-friendly desktop application. It provides a centralized interface to manage granite stock, track orders, view payment information, and collect customer feedback.

## Features

- **Login Interface:** Provides a login screen to access the application.
- **Dashboard:** Centralized dashboard for accessing different modules.
- **Granite Management:** Add granite details, including type, price, height, weight, color, and stock.
- **Inventory Management:** View granite inventory and filter products based on color.
- **Order Management:** View customer orders and their status.
- **Payment Management:** View payment status and payment history.
- **Customer Feedback:** Submit and view customer feedback with ratings.
- **Database Integration:** Stores and manages application data using SQLite.

## Technologies Used

- Python
- Tkinter – GUI development
- SQLite – Database management
- ttk – Table views and dropdown menus

## Project Structure

```text
Granite-Information-System/
│
├── authentication.py
├── granites.db
└── README.md
```

## Database Tables

The application uses SQLite with the following tables:

- **granites:** Stores granite type, price, dimensions, color, and stock.
- **orders:** Stores order details, customer names, and order status.
- **feedback:** Stores customer feedback, ratings, and dates.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Granite-Information-System
```

### 3. Run the Application

```bash
python authentication.py
```

## Requirements

- Python 3.x
- Tkinter
- SQLite3



## Author

Developed as a Python desktop application project.
