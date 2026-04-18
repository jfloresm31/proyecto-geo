from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ['DB_HOST'],
        database=os.environ['DB_NAME'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASS']
    )

@app.route('/puntos', methods=['GET'])
def get_puntos():
    categoria = request.args.get('categoria')
    lat = request.args.get('lat')
    lon = request.args.get('lon')
    radio = request.args.get('radio', 5000) # 5km por defecto

    conn = get_db_connection()
    cur = conn.cursor()

    query = "SELECT id, nombre, descripcion, categoria, ST_X(ubicacion) as lon, ST_Y(ubicacion) as lat FROM puntos_interes WHERE 1=1"
    params = []

    if categoria:
        query += " AND categoria = %s"
        params.append(categoria)

    # Filtro por proximidad (ST_DWithin usa metros)
    if lat and lon:
        query += " AND ST_DWithin(ubicacion::geography, ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography, %s)"
        params.extend([float(lon), float(lat), float(radio)])

    cur.execute(query, params)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    puntos = [{"id": r[0], "nombre": r[1], "descripcion": r[2], "categoria": r[3], "longitud": r[4], "latitud": r[5]} for r in rows]
    return jsonify(puntos)

@app.route('/puntos', methods=['POST'])
def add_punto():
    data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO puntos_interes (nombre, descripcion, categoria, ubicacion) VALUES (%s, %s, %s, ST_SetSRID(ST_MakePoint(%s, %s), 4326))",
        (data['nombre'], data['descripcion'], data['categoria'], data['longitud'], data['latitud'])
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"mensaje": "Punto registrado exitosamente"}), 201
