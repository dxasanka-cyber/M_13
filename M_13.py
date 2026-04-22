from flask import Flask
import mysql.connector

db_connection = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='1234',
    database='airport'
)

app = Flask(__name__)


# Prime Number
@app.route('/prime_number/<number>')
def prime(number):
    n = int(number)
    is_prime = True
    if n < 2:
        is_prime = False
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break
    return {"Number": n, "isPrime": is_prime}


#Airport
@app.route('/airport/<icao>')
def airport(icao):
    cursor = db_connection.cursor()
    sql = "SELECT name, municipality FROM airport WHERE ident = %s"
    cursor.execute(sql, (icao,))
    result = cursor.fetchone()
    cursor.close()

    if result:
        return {"ICAO": icao, "Name": result[0], "Location": result[1]}
    else:
        return {"error": "not found"}


if __name__ == '__main__':
    app.run()