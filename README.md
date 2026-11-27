# Billing Web Application

A Flask-based billing and inventory management application for recording sales,
purchases, customers, suppliers, products, and expenses.

## Features

- Create and manage bills and invoices
- Create and manage purchases
- Maintain customer and supplier (party) records
- Track product stock, sales, purchase prices, and selling prices
- Record rent, electricity, salary, repair, transport, personal use, and other expenses
- Search customers, parties, and products with autocomplete
- Update and delete products, customers, parties, bills, and purchases

## Technology Stack

- Python and Flask
- Flask-SQLAlchemy
- Flask-CORS
- SQLAlchemy
- MySQL
- PyMySQL
- HTML, CSS, and JavaScript

## Project Structure

```text
BillingWebApplication/
├── app.py            # Flask application, routes, and API endpoints
├── model.py          # SQLAlchemy database models
├── myapp.wsgi       # Apache/WSGI application entry point
├── templates/        # HTML pages
└── static/           # Images and static assets
```

## Prerequisites

- Python 3.10 or later
- MySQL or MariaDB
- A MySQL database named `billing_app`
- A Python virtual environment (recommended)

## Installation

1. Open a terminal in the project directory.

2. Create and activate a virtual environment:

   ```powershell
   py -3.10 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the required Python packages:

   ```powershell
   pip install flask flask-sqlalchemy flask-cors pymysql sqlalchemy
   ```

4. Create the MySQL database:

   ```sql
   CREATE DATABASE billing_app;
   ```

5. Confirm the database settings in `app.py`. The default configuration is:

   ```text
   mysql+pymysql://root:@localhost/billing_app
   ```

   Update the username, password, and host if your MySQL credentials differ.

## Running the Application

Start the Flask development server:

```powershell
python app.py
```

Open `http://127.0.0.1:5000/login` in a browser.

The application creates its database tables automatically when `app.py` starts.

## Available Pages

| Page | URL |
| --- | --- |
| Login | `/login` |
| Register | `/register` |
| Billing | `/billing` |
| Purchases | `/purchase` |
| Purchase list | `/purchase_list` |
| Customer list | `/customer_list` |
| Party/supplier list | `/party_list` |
| Invoice list | `/invoice_list` |
| Product list | `/product_list` |
| Expenses | `/expenses` |

## Main API Routes

- `GET /products`, `GET /customers`, `GET /parties`, `GET /bills`, `GET /purchases`
- `GET /products/autocomplete?q=<term>`
- `GET /customers/autocomplete?q=<term>`
- `GET /party/autocomplete?q=<term>`
- `POST /newbill`, `POST /newpurchase`
- `POST /customer`, `POST /party`, `POST /expense`
- `PUT /updateproduct`, `PUT /updatecustomer`, `PUT /updateparty`
- `DELETE /product/<id>`, `DELETE /customer/<id>`, `DELETE /party/<id>`
- `DELETE /bill/<id>`, `DELETE /purchase/<id>`

## WSGI Deployment

The `myapp.wsgi` entry point expects the project to be available at:

```text
C:/xampp/htdocs/BillingWebApplication
```

Configure Apache or another WSGI server accordingly, and update the path in
`myapp.wsgi` if the project is located elsewhere.
