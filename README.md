# Intelligent Grid Restoration: Fault Detection and Automated Healing Techniques

An IoT-enabled self-healing smart grid prototype combined with a Machine Learning electricity demand forecasting web application[cite: 11]. The hardware subsystem detects distribution line faults, isolates affected segments, automatically reroutes power, and dispatches instant Telegram alerts, while the web application uses **Random Forest Regression** to forecast electricity demand from electrical, weather, and calendar features[cite: 11].

---

## Key Features

- **Real-Time Grid & Environmental Monitoring:** Continuously monitors voltage, current, power, temperature, and humidity across grid sections using Arduino hardware and sensors[cite: 11].
- **Automated Fault Detection & Self-Healing:** Detects short circuits, overloads, and line interruptions, isolates faulty poles/branches via relay switching, and reroutes power through alternate paths within 1.5–2 seconds[cite: 11].
- **Local & Remote Fault Alerting:** Displays live grid status (`No Faults...`, `Pole 6 Fault...`, `Humidity`, `Temp`) on a 16x2 LCD with buzzer alarms, while NodeMCU (ESP8266) sends real-time fault notifications to a Telegram bot[cite: 11, 12, 14, 15].
- **Electricity Demand Forecasting (ML):** Trains a Random Forest Regressor (`TRAIN.ipynb`) on historical/sensor data (`DATASET.csv`) to predict electricity demand in kWh (~92–94% reported accuracy)[cite: 11, 17].
- **Flask Web Dashboard & SQLite Auth:** Provides user sign-up/sign-in (`database.py`, `database.db`) and an interactive prediction interface (`app.py`) to forecast electricity demand[cite: 1, 10, 17].

---

## Screenshots

<!-- Replace the path below with your uploaded architecture diagram image -->
<img width="902" height="733" alt="image" src="https://github.com/user-attachments/assets/dc43f62d-221b-420e-8c17-2d59f491e2ff" />
<img width="940" height="661" alt="image" src="https://github.com/user-attachments/assets/a3c42128-cc69-4ddd-b859-c84191cecb5a" />
<img width="895" height="709" alt="image" src="https://github.com/user-attachments/assets/1df61509-29dc-4637-b87c-9391c0fe87cc" />






---

## Repository Structure

```text
Intelligent-grid-restoration-Fault-detection-and-Automated-healing-techniques/
├── DATASET.csv       # Historical & sensor dataset for model training
├── TRAIN.ipynb       # Jupyter Notebook for preprocessing, training & evaluating Random Forest
├── TEST.py           # Script for testing model predictions
├── app.py            # Flask web application (authentication + electricity demand prediction)
├── database.py       # SQLite database initialization & user management helper
├── database.db       # SQLite database storing user credentials
└── README.md         # Project documentation
