# Billing System Web Application

A complete billing system built with Flask and MongoDB for managing products, customers, and generating bills.

## Features

- **Product Management**: Add, view, and delete products with pricing and stock management
- **Customer Management**: Automatic customer creation and management
- **Bill Generation**: Create bills by selecting products and customers
- **Bill Tracking**: View all generated bills with detailed information
- **Stock Management**: Automatic stock deduction when bills are generated
- **Responsive Design**: Bootstrap-based responsive UI

## Requirements

- Python 3.7+
- MongoDB
- Web browser

## Installation & Setup

1. **Clone or download the project**
   ```bash
   cd billing_web
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start MongoDB**
   - Make sure MongoDB is running on localhost:27017
   - Or update the connection string in `db.py` if using MongoDB Atlas

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Open your web browser and go to: http://127.0.0.1:5000

## Usage

### Getting Started
1. **Add Products**: Start by adding products with their prices and stock quantities
2. **Generate Bills**: Create bills by selecting products and entering customer information
3. **View Reports**: Check all generated bills and customer data

### Features Overview

#### Products Page (`/products`)
- Add new products with name, price, and stock quantity
- View all products with stock status indicators
- Delete products (with confirmation)

#### Billing Page (`/billing`)
- Select multiple products with quantities
- Enter customer information
- Automatic stock validation
- Generate bills instantly

#### Bills Page (`/bills`)
- View all generated bills
- See customer details, items, and totals
- Access detailed bill views
- Chronological listing (newest first)

#### Customers Page (`/customers`)
- View all customers
- See customer contact information
- Track customer activity

## Database Schema

### Products Collection
```json
{
  "_id": ObjectId,
  "name": "Product Name",
  "price": 99.99,
  "stock": 50
}
```

### Customers Collection
```json
{
  "_id": ObjectId,
  "name": "Customer Name",
  "phone": "1234567890"
}
```

### Bills Collection
```json
{
  "_id": ObjectId,
  "Customer": {
    "name": "Customer Name",
    "phone": "1234567890"
  },
  "items": [
    {
      "product_id": "product_object_id",
      "name": "Product Name",
      "price": 99.99,
      "quantity": 2,
      "amount": 199.98
    }
  ],
  "total_amount": 199.98,
  "created_at": "2025-09-07T20:19:18"
}
```

## File Structure

```
billing_web/
├── app.py              # Main Flask application
├── db.py               # Database connection
├── requirements.txt    # Python dependencies
├── templates/          # HTML templates
│   ├── base.html       # Base template with navigation
│   ├── index.html      # Dashboard/home page
│   ├── products.html   # Product management
│   ├── billing.html    # Bill generation form
│   ├── bills.html      # Bills listing
│   ├── bill_detail.html# Individual bill view
│   └── customers.html  # Customer listing
└── static/
    └── style.css       # Custom styles (if any)
```

## API Endpoints

- `GET /` - Dashboard/Home page
- `GET/POST /products` - Products management
- `POST /products/delete/<pid>` - Delete product
- `GET/POST /billing` - Bill generation
- `GET /bills` - Bills listing
- `GET /bill/<bill_id>` - Bill details
- `GET /customers` - Customers listing

## Security Notes

- This is a development application
- The secret key should be changed for production
- Consider adding user authentication for production use
- Validate all inputs properly

## Troubleshooting

### Common Issues

1. **MongoDB Connection Error**
   - Ensure MongoDB is running
   - Check connection string in `db.py`

2. **Port Already in Use**
   - Kill existing Python processes: `taskkill /f /im python.exe`
   - Or change the port in `app.py`

3. **Template Errors**
   - Check that all template files exist
   - Verify proper indentation in templates

## Contributing

Feel free to submit issues and enhancement requests!
