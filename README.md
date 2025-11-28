# Billing API

This is a Billing API service for managing invoices, transactions and customers. Maded with FastAPI and Python 3.

## How to use this repository?

1. Create a virtual environment:

   ```sh
   python3 -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

2. Install dependencies:

   ```sh
   pip install -r requirements.txt
   ```

3. Run the FastAPI server:

   ```sh
   fastapi dev app/main.py
   ```

4. Explore the API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Unit Tests

To run the unit tests, use the following command:

```sh
pytest app/tests/test_customer.py -v
```

## Environment Variables

You can set the following environment variables to configure the authentication:

- `AUTH_USER`: The username for basic authentication (default: `admin`).
- `AUTH_PASS`: The password for basic authentication (default: `secret`).

Set them in your terminal before running the server:

```sh
export AUTH_USER="your_username"
export AUTH_PASS="your_password"
```

> **NOTE:** you can use next template to quickly start your apis with all standard features: [FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template)