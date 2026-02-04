from flask import Flask, render_template, jsonify, request
from db import insert_plate, get_recent_logs, get_all_slots, get_all_vehicles
from vehicle_entry import add_vehicle
from vehicle_exit import process_exit
import threading

app = Flask(__name__)

latest_plate = None
lock = threading.Lock()

# ------------------ ROUTES ------------------

@app.route('/')
def index():
    logs = get_recent_logs(10)
    return render_template('index.html', logs=logs)

@app.route('/entry')
def entry_page():
    return render_template('entry.html')

@app.route('/exit')
def exit_page():
    return render_template('exit.html')

@app.route('/get_latest_plate')
def get_latest_plate():
    global latest_plate
    return jsonify({'plate_number': latest_plate})

@app.route('/vehicle_entry', methods=['POST'])
def vehicle_entry():
    global latest_plate
    plate = request.json.get('plate_number')

    if not plate:
        return jsonify({"error": "Plate number missing!"}), 400

    with lock:
        latest_plate = plate
        add_vehicle(plate)

    return jsonify({"message": f"Vehicle {plate} entered successfully."}), 200

@app.route('/vehicle_exit', methods=['POST'])
def vehicle_exit():
    plate = request.json.get('plate_number')

    if not plate:
        return jsonify({"error": "Plate number missing!"}), 400

    process_exit(plate)
    return jsonify({"message": f"Vehicle {plate} exited successfully."}), 200

@app.route('/api/get_slots')
def api_get_slots():
    return jsonify({"slots": get_all_slots()})


@app.route('/api/get_vehicles')
def api_get_vehicles():
    return jsonify({"vehicles": get_all_vehicles()})


# ------------------ MAIN ------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)
