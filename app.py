from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="UR_DB_PASSWORD",
    database="vehicle_service_db"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/customers')
def customers():

    cursor.execute("SELECT * FROM customers")

    all_customers = cursor.fetchall()

    return render_template(
        'customers.html',
        customers=all_customers
    )

@app.route('/add_customer', methods=['POST'])
def add_customer():

    customer_name = request.form['customer_name']
    phone_number = request.form['phone_number']
    address = request.form['address']

    sql = """
    INSERT INTO customers
    (customer_name, phone_number, address)
    VALUES (%s, %s, %s)
    """

    values = (customer_name, phone_number, address)

    cursor.execute(sql, values)
    db.commit()

    return "Customer Added Successfully"

@app.route('/add_vehicle')
def add_vehicle():
    return render_template('add_vehicle.html')

@app.route('/save_vehicle', methods=['POST'])
def save_vehicle():

    customer_id = request.form['customer_id']
    vehicle_number = request.form['vehicle_number']
    vehicle_brand = request.form['vehicle_brand']
    vehicle_model = request.form['vehicle_model']

    sql = """
    INSERT INTO vehicles
    (customer_id, vehicle_number, vehicle_model, vehicle_brand)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        customer_id,
        vehicle_number,
        vehicle_model,
        vehicle_brand
    )

    cursor.execute(sql, values)
    db.commit()

    return "Vehicle Added Successfully"

@app.route('/add_service')
def add_service():
    return render_template('add_service.html')

@app.route('/save_service', methods=['POST'])
def save_service():

    vehicle_id = request.form['vehicle_id']
    service_type = request.form['service_type']
    service_date = request.form['service_date']
    service_status = request.form['service_status']

    sql = """
    INSERT INTO services
    (vehicle_id, service_type, service_date, service_status)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        vehicle_id,
        service_type,
        service_date,
        service_status
    )

    cursor.execute(sql, values)
    db.commit()

    return "Service Added Successfully"

@app.route('/add_customer_page')
def add_customer_page():
    return render_template('add_customer.html')

@app.route('/services')
def services():

    cursor.execute("SELECT * FROM services")

    all_services = cursor.fetchall()

    return render_template(
        'services.html',
        services=all_services
    )

@app.route('/search')
def search():
    return render_template('search.html')

@app.route('/search_result', methods=['POST'])
def search_result():

    vehicle_number = request.form['vehicle_number'].strip()

    cursor.execute(
        "SELECT * FROM vehicles WHERE vehicle_number = %s",
        (vehicle_number,)
    )

    vehicle = cursor.fetchone()

    if vehicle:
        return render_template(
            'search_result.html',
            vehicle=vehicle
        )
    else:
        return "Vehicle Not Found"

if __name__ == '__main__':
    app.run(debug=True)