# 🔐 AI Room Security Camera

An AI-powered local security camera system built with **Python, OpenCV, MediaPipe, and InsightFace**.

The system monitors a room using a webcam, detects faces, recognizes authorized people, and can trigger security alerts when an unknown person is detected.

> 🚧 **Project Status:** Work in Progress — currently under active development.

---

## ✨ Features

* 📷 Real-time webcam monitoring
* 👤 Face detection
* 🧠 AI-powered face recognition
* ✅ Authorized-person detection
* 🚨 Unknown-person detection
* 📸 Security snapshot capture
* 🔊 Alarm/siren support
* 📧 Email security alerts
* 🗄️ Local event logging with SQLite
* 📝 Security logging
* ⚙️ Configurable security settings
* 🔒 Local-first processing
* 🐍 Built with Python

---

## 🏗️ System Architecture

```text
                    USB CAMERA
                        │
                        ▼
                ┌───────────────┐
                │ Capture Frame │
                └───────┬───────┘
                        │
                        ▼
                ┌───────────────┐
                │ Face Detection│
                └───────┬───────┘
                        │
                        ▼
                ┌───────────────┐
                │ Face Embedding│
                └───────┬───────┘
                        │
                        ▼
                ┌───────────────┐
                │ Face Matching │
                └───────┬───────┘
                        │
                ┌───────┴────────┐
                │                │
                ▼                ▼
           AUTHORIZED         UNKNOWN
                │                │
                ▼                ▼
             IGNORE         SECURITY EVENT
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
                 Snapshot      Alarm         Email
                    │            │            │
                    └────────────┼────────────┘
                                 ▼
                           Event Database
```

---

## 🧠 How It Works

The system follows a simple security pipeline:

```text
Camera
  ↓
Video Frame
  ↓
Face Detection
  ↓
Face Embedding
  ↓
Face Comparison
  ↓
Authorized / Unknown
  ↓
Security Response
```

### Authorized Person

If the detected face matches an authorized face:

```text
AUTHORIZED
     ↓
No alarm
No email
Continue monitoring
```

### Unknown Person

If the face does not match:

```text
UNKNOWN
   ↓
Confirm detection
   ↓
Security event
   ├── Capture image
   ├── Trigger alarm
   ├── Send email
   └── Save event
```

---

## 🛠️ Technology Stack

| Technology    | Purpose                            |
| ------------- | ---------------------------------- |
| Python        | Main programming language          |
| OpenCV        | Camera access and image processing |
| MediaPipe     | Face detection                     |
| InsightFace   | Face recognition and embeddings    |
| ONNX Runtime  | AI model inference                 |
| NumPy         | Numerical/image processing         |
| SQLite        | Local event database               |
| SMTP          | Email notifications                |
| python-dotenv | Environment variables              |
| Git           | Version control                    |

---

## 📁 Project Structure

```text
ai-room-security-camera/
│
├── app/
│   ├── camera_test.py
│   ├── capture_face.py
│   ├── face_detection_test.py
│   ├── recognize_face.py
│   └── security.py
│
├── data/
│   └── authorized/
│
├── models/
│   └── blaze_face_short_range.tflite
│
├── events/
│
├── sounds/
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── run.py
```

> Some directories and components will be added as development continues.

---

## 💻 Requirements

### Hardware

Currently:

* Mac computer
* USB webcam

Future hardware:

* Raspberry Pi
* USB camera
* PIR motion sensor
* Buzzer/siren
* Relay module

### Software

* macOS
* Python 3.12+
* Git
* VS Code

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/samsim432/ai-room-security-camera.git
```

Enter the project:

```bash
cd ai-room-security-camera
```

---

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

You should see:

```text
(.venv)
```

in your terminal.

---

### 3. Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📷 Test the Camera

Run:

```bash
python app/camera_test.py
```

The webcam should open and display a live video feed.

Press:

```text
q
```

to quit.

---

## 👤 Capture Authorized Face Data

Run:

```bash
python app/capture_face.py
```

The system will use the camera to capture face images for the authorized user.

The goal is to create a local representation of the authorized person that can later be compared with faces detected by the security system.

---

## 🔎 Test Face Detection

Run:

```bash
python app/face_detection_test.py
```

A bounding box should appear around detected faces.

Example:

```text
┌─────────────────────┐
│                     │
│       YOUR FACE     │
│                     │
└─────────────────────┘
```

---

## 🧠 Face Recognition

The recognition system uses **face embeddings**.

Instead of comparing two images pixel-by-pixel, the AI converts a face into a numerical representation.

Conceptually:

```text
Face Image
    ↓
AI Model
    ↓
Face Embedding
    ↓
[0.21, -0.43, 0.87, ...]
```

The system then compares the detected embedding with the authorized person's embedding.

---

## 🚨 Security Logic

The planned security logic is:

```text
Person detected
      ↓
Face detected
      ↓
Recognize face
      ↓
   ┌──┴──┐
   │     │
   ▼     ▼
 ME    UNKNOWN
   │     │
   ▼     ▼
Ignore  Confirm
          ↓
      Security Event
          │
     ┌────┼─────┐
     ▼    ▼     ▼
   Photo Alarm Email
          │
          ▼
       Database
```

---

## 🛡️ False Alarm Prevention

The system will not immediately trigger an alarm because of one incorrect frame.

Instead, it will use mechanisms such as:

* Consecutive-frame confirmation
* Recognition thresholds
* Minimum detection duration
* Alert cooldown
* Duplicate-event prevention

Example:

```text
Frame 1 → UNKNOWN
Frame 2 → UNKNOWN
Frame 3 → UNKNOWN
Frame 4 → UNKNOWN
             ↓
       Confirmed Event
             ↓
          ALERT
```

---

## 📸 Security Events

Security snapshots will be stored locally.

Example:

```text
events/
└── 2026-08-30_13-20-15_unknown.jpg
```

Each event can contain:

* Date
* Time
* Identity
* Snapshot
* Alarm status
* Email status

---

## 🔒 Privacy

This project is designed with a **local-first approach**.

The goal is to process camera footage locally instead of continuously uploading video to the cloud.

Important security practices:

* Do not commit `.env`
* Do not hard-code passwords
* Protect captured images
* Delete old security events when no longer required
* Store only the biometric data necessary for recognition
* Test recognition carefully before relying on it

Face recognition is not perfect and can produce false positives or false negatives.

---

## 🔑 Environment Variables

Sensitive configuration should be stored in `.env`.

Example:

```env
EMAIL_ADDRESS=
EMAIL_APP_PASSWORD=
ALERT_EMAIL=
```

Never put real passwords directly inside Python source code.

`.env` should remain excluded from Git.

---

## 🧪 Testing

The project will be tested against scenarios such as:

### Test 1 — Nobody

```text
Camera → No person
Result → SAFE
```

### Test 2 — Authorized Person

```text
Camera → Authorized face
Result → SAFE
Alarm → OFF
Email → NOT SENT
```

### Test 3 — Unknown Person

```text
Camera → Unknown face
Result → SECURITY EVENT
Alarm → ON
Snapshot → SAVED
Email → SENT
```

### Test 4 — Repeated Detection

```text
Unknown person remains in room
        ↓
Cooldown protection
        ↓
No email spam
```

### Test 5 — Camera Failure

```text
Camera disconnected
        ↓
System detects camera failure
        ↓
Error logged
```

### Test 6 — Internet Failure

```text
Internet unavailable
        ↓
Local security continues
        ↓
Email marked as failed
```

---

## 📊 Performance

The system will eventually separate camera FPS from AI processing.

For example:

```text
Camera:
30 FPS

AI processing:
5–10 FPS

Display:
30 FPS
```

There is usually no need to run expensive face recognition on every frame.

Performance optimization may include:

* Frame skipping
* Lower camera resolution
* Processing every Nth frame
* Smaller AI models
* Detection cooldown
* Efficient image resizing

---

## 🗺️ Development Roadmap

### Phase 1 — Environment

* [x] Python environment
* [x] Virtual environment
* [x] OpenCV
* [x] MediaPipe
* [x] InsightFace
* [x] Git repository

### Phase 2 — Camera

* [x] Webcam access
* [x] Live video
* [x] Camera testing

### Phase 3 — Face Data

* [x] Authorized face capture
* [ ] Improve face dataset
* [ ] Face embedding storage

### Phase 4 — Recognition

* [x] Face detection
* [ ] Face recognition
* [ ] Similarity threshold
* [ ] Multiple-person recognition

### Phase 5 — Security

* [ ] Unknown-person confirmation
* [ ] Cooldown system
* [ ] Security event detection
* [ ] Snapshot capture

### Phase 6 — Alerts

* [ ] Computer alarm
* [ ] Email notification
* [ ] Email image attachment

### Phase 7 — Database

* [ ] SQLite
* [ ] Event history
* [ ] Event status tracking

### Phase 8 — Dashboard

* [ ] Local web dashboard
* [ ] Live camera feed
* [ ] Security status
* [ ] Event history
* [ ] Saved snapshots

### Phase 9 — Hardware

* [ ] Raspberry Pi
* [ ] PIR sensor
* [ ] Physical buzzer
* [ ] Relay
* [ ] Auto-start
* [ ] Headless operation

### Phase 10 — Advanced Features

* [ ] Night vision
* [ ] Telegram notifications
* [ ] Discord notifications
* [ ] Better performance
* [ ] Multiple authorized users

---

## 🍓 Raspberry Pi Future Architecture

Once the Mac version is stable, the system can be migrated to Raspberry Pi.

```text
                 Raspberry Pi
                      │
        ┌─────────────┼─────────────┐
        │             │             │
     Camera          PIR          GPIO
        │             │             │
        ▼             ▼             ▼
    AI Vision    Motion Trigger   Siren
        │
        ▼
 Face Recognition
        │
    ┌───┴────┐
    ▼        ▼
Authorized Unknown
    │        │
    ▼        ▼
 Ignore    Security Event
              │
       ┌──────┼──────┐
       ▼      ▼      ▼
     Photo  Siren  Email
```

---

## ⚠️ Disclaimer

This project is an educational and personal security project.

Face recognition systems can make mistakes.

The system should **not be considered a guaranteed security system**.

Always test the complete setup under real-world conditions before relying on it for security.

---

## 🤝 Contributing

Contributions, ideas, bug reports, and improvements are welcome.

If you want to contribute:

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature/my-feature
```

3. Make your changes.
4. Commit your changes.

```bash
git commit -m "Add my feature"
```

5. Push the branch.

```bash
git push origin feature/my-feature
```

6. Open a Pull Request.

---

## 📜 License

This project will be released under an open-source license.

License details will be added as the project develops.

---

## ⭐ Project

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

Built with Python, Computer Vision, and AI.
