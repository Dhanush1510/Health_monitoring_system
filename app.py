from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='static')
CORS(app)

# Risk labels
label_map = {
    0: "Normal",
    1: "Mild Environmental Risk",
    2: "Heat Stress Risk",
    3: "Abnormal ECG/Pulse",
    4: "Multiple Risk"
}

def assess_risk(temperature, humidity, gas, ecg, heartbeat):
    env_risk = False
    heat_risk = False
    ecg_pulse_risk = False

    # Temperature thresholds (°C)
    if temperature > 30 or temperature < 5:
        heat_risk = True
    elif not (18 <= temperature <= 24):
        env_risk = True

    # Humidity thresholds (%)
    if humidity > 60 or humidity < 30:
        env_risk = True

    # Gas thresholds (MQ135, arbitrary units)
    if gas > 100:
        env_risk = True

    # Heartbeat thresholds (bpm)
    if heartbeat < 60 or heartbeat > 100:
        ecg_pulse_risk = True

    # ECG thresholds (assumed ADC range)
    if ecg < 500 or ecg > 1500:
        ecg_pulse_risk = True

    # Risk assessment logic
    if heat_risk:
        return 2  # Heat Stress Risk
    elif ecg_pulse_risk and env_risk:
        return 4  # Multiple Risk
    elif ecg_pulse_risk:
        return 3  # Abnormal ECG/Pulse
    elif env_risk:
        return 1  # Mild Environmental Risk
    else:
        return 0  # Normal

@app.route('/')
def home():
    return send_from_directory('static', 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    try:
        temperature = float(data['temperature'])
        humidity = float(data['humidity'])
        gas = float(data['mq135'])
        ecg = float(data['ecg'])
        heartbeat = float(data['heartbeat'])

        risk_code = assess_risk(temperature, humidity, gas, ecg, heartbeat)
        readable_label = label_map.get(risk_code, "Unknown")
        return jsonify({'prediction': readable_label})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)