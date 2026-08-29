# Django POS Billing System

A robust, backend-driven Point of Sale (POS) system built with Django and PostgreSQL. This application streamlines the checkout process for cashiers by dynamically calculating taxes, generating itemized invoices, computing optimal cash change denominations, and automatically emailing digital receipts to customers.

---

## Application Workflow & Features

**1. Clean Billing Interface**  
The initial billing dashboard provides a distraction-free, table-based UI for cashiers to input customer details and till denominations.  
![Empty Billing Page](screenshots/1.png)  

**2. Dynamic Checkout Processing**  
Cashiers can dynamically add multiple products to a single transaction. The system accepts the product IDs, quantities, and the total cash provided by the customer.  
![Filled Billing Page](screenshots/2.png)  

**3. Automated Invoice & Change Summary**  
Upon generation, the system calculates the unit prices, tax payable, and total net price. It also utilizes a greedy algorithm to tell the cashier the exact count of currency notes to return as balance.  
![Invoice Summary](screenshots/3.png)  

**4. Purchase History Lookup**  
A dedicated portal allows staff to search for past transactions using a customer's email address.  
![Purchase History Search](screenshots/4.png)  

**5. Seamless Record Retrieval**  
Search results instantly pull up historical invoices, displaying the date, time, and net price, with the option to view the full itemized receipt.  
![Purchase History Results](screenshots/5.png)  

**6. Inventory & System Administration**  
The built-in Django Admin panel handles backend management securely.
* **Denominations:** Manage the shop's available cash drawer notes.  
  ![Admin - Denominations](screenshots/6.png)  
* **Invoice Items:** View granular data on every product sold.  
  ![Admin - Invoice Items](screenshots/7.png)  
* **Invoices:** Track the status and total value of all generated bills.  
  ![Admin - Invoices](screenshots/8.png)  
* **Products:** Manage available stock, pricing, and tax brackets for store inventory.  
  ![Admin - Products](screenshots/9.png)  

**7. PostgreSQL Database Integration**  
All models are strictly mapped to a PostgreSQL database for reliable data persistence. 
* **Denomination Table:**  
  ![PostgreSQL Denominations](screenshots/10.png)  
* **Product Table:**  
  ![PostgreSQL Products](screenshots/11.png) 

**8. Asynchronous Email Dispatch**  
Upon a successful transaction, the system automatically triggers an email containing the digital invoice summary directly to the customer's inbox.  
![Email Notification](screenshots/12.png)  

---

## Local Setup Instructions

To run this project locally, ensure you have Python and PostgreSQL installed on your machine.

1. **Clone the repository:**
   ```bash
   git clone https://github.com/DevanandSB/Django-Billing-System.git
   cd Django-Billing-System

2. **Set up the virtual environment:**

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt

4. **Setup .env file (Paste this and change according to your needs)**
   ```bash
   SECRET_KEY=your_secret_key
   DEBUG=True
   ENGINE=django.db.backends.postgresql
   NAME=BillingSystem
   USER=postgres
   PASSWORD=your_password
   HOST=localhost
   PORT=5432

   EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USE_TLS=True
   EMAIL_HOST_USER=your_email@gmail.com
   EMAIL_HOST_PASSWORD=your_app_password
   
5. **Migrate Database and Create Superuser**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser

6. **Populate the Database (Crucial Step):**  
Before you can generate your first bill, you must seed the database.

* **Start the server:** `python manage.py runserver`
* **Log into the Django admin panel:** Navigate to `http://127.0.0.1:8000/admin`
* **Add Products:** Create a few items with their available stock, unit price, and tax percentage.
* **Add Denominations:** Populate your shop's till with the initial currency counts (e.g., 500, 100, 50, 20, 10, 5, 2, 1).

7. **Start Billing**
That's all
