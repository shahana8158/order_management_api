Order Management API - Django REST Framework

Overview
--------
This project is a simple Order Management API built using Django and Django REST Framework.
It allows managing customers, products, and orders with nested order items.
Token-based authentication is used to secure all APIs.

Tech Stack
----------
- Python
- Django
- Django REST Framework
- DRF Token Authentication
- SQLite

Features
--------
- Create customers
- List products
- Create orders with nested items
- Retrieve order details with total amount
- Update order status using PATCH
- Filter orders by status
- Token-based authentication

Setup Instructions
------------------
1. Clone the repository
2. Create virtual environment
3. Install dependencies
4. Run migrations
5. Create superuser
6. Start server

Commands
--------
python -m venv venv
venv/scripts/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

Authentication
--------------
This project uses DRF TokenAuthentication.

Generate token:
POST /api/token/

Use token in header:
Authorization: Token <your_token>

API Endpoints
-------------
POST   /api/customers/        Create customer
GET    /api/products/         List products
POST   /api/orders/           Create order
GET    /api/orders/<id>/      Order details
PATCH  /api/orders/<id>/      Update order status
GET    /api/orders/?status=Delivered   Filter orders

Business Logic
--------------
- Order item price is stored from product price at order creation time.
- Total amount is calculated from order items.
- Product price changes do not affect existing orders.

Testing
-------
- GET requests can be tested in browser using DRF UI.
- POST and PATCH requests should be tested using Postman with token.

Notes
-----
- Nested lists are not supported in DRF HTML form.
- SessionAuthentication is enabled for browser testing.

Author
------
Shahana
