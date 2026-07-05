# Smart_Inventory_And_Billing_System

# 🏪 Smart Inventory and Billing System

A simple **Inventory, Customer, and Sales/Billing Management System** built with **Python**, **PostgreSQL**, and a **Streamlit** web interface (with an optional command-line interface as well).

## ✨ Features

- **Customer Management** – Add, update, delete, and view customers
- **Product Management** – Add, update, delete, and view products/inventory
- **Sales Management** – Create sales, add sale items, generate bills
- **Analytics** – Total sales by date range, top-selling products, sales by customer
- **Two interfaces**:
  - `app.py` – Streamlit web dashboard
  - `main.py` – Command-line (terminal) menu-driven interface

## 🛠️ Tech Stack

- **Python 3**
- **PostgreSQL** (database)
- **psycopg2** (PostgreSQL driver)
- **Streamlit** (web UI)
- **python-dotenv** (environment variable management)

## 📂 Project Structure

```
SMART_INVENTORY_AND_BILLING_SYSTEM/
├── app.py              # Streamlit web application (main entry point for web UI)
├── main.py             # CLI entry point
├── Database.py         # Database connection setup
├── Customers.py        # Customer CRUD operations
├── Products.py         # Product/Inventory CRUD operations
├── Sales.py            # Sales operations & analytics
├── SalesItem.py        # Sale items table/model
├── requirements.txt    # Python dependencies
├── .env.example        # Sample environment variable file
├── .gitignore
└── README.md
```

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/SMART_INVENTORY_AND_BILLING_SYSTEM.git
cd SMART_INVENTORY_AND_BILLING_SYSTEM
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up PostgreSQL
Make sure PostgreSQL is installed and running, and create a database (e.g. `ecommerce`).

### 5. Configure environment variables
Copy `.env.example` to `.env` and fill in your actual database credentials:
```bash
cp .env.example .env
```
Then edit `.env`:
```
DB_HOST=localhost
DB_NAME=ecommerce
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_PORT=5432
```

> ⚠️ **Never commit your real `.env` file to GitHub.** It's already excluded via `.gitignore`.

### 6. Run the application

**Web app (Streamlit):**
```bash
streamlit run app.py
```

**CLI app:**
```bash
python main.py
```

## 🗄️ Database Schema

- **customers** – id, name, contact
- **products** – id, name, description, price, quantity
- **sales** – id, customer_id (FK), date, total_amount
- **sale_items** – id, sale_id (FK), product_id (FK), quantity, price

Tables are auto-created on first run if they don't already exist.

## 📌 Notes / Future Improvements

- Add input validation and parameterized updates (currently some update queries build SQL with f-strings, which should be refactored to fully parameterized queries for better security).
- Add authentication for multi-user access.
- Add unit tests.

## 📄 License

This project is open source and available for personal/educational use.
