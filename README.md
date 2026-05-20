# SmartVision AI

## Intelligent Attendance & Security Monitoring System

SmartVision AI is a real-time computer vision-based attendance and monitoring system developed using Python, Flask, and OpenCV.

The system captures live webcam video, detects human faces in real time, and automatically records attendance with timestamps. The project is designed to automate traditional attendance systems and demonstrate intelligent monitoring using computer vision technologies.

---

## Features

- Real-time webcam face detection
- Automated attendance logging
- Live video streaming using Flask
- Attendance record management
- CSV-based attendance storage
- Responsive web interface
- Computer vision integration with OpenCV
- Clean and modular project structure

---

## Technologies Used

### Programming Language
- Python

### Backend Framework
- Flask

### Computer Vision
- OpenCV

### Data Handling
- Pandas

### Frontend
- HTML
- CSS

### Version Control
- Git
- GitHub

---

## Project Architecture

```text
Webcam Input
      ↓
OpenCV Face Detection
      ↓
Attendance Processing
      ↓
CSV Data Storage
      ↓
Flask Web Dashboard
```

---

## Project Structure

```bash
SmartVision-AI/
│
├── app.py
├── attendance.csv
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── attendance.html
│
└── screenshots/
    ├── detection.png
    └── attendance.png
```

---

## Screenshots

### Live Face Detection

![Detection](screenshots/detection.png)

### Attendance Dashboard

![Attendance](screenshots/attendance.png)

---

## Installation & Setup

### Clone Repository

```bash
git clone https://github.com/MdSamsudeen07/SmartVision-AI.git
```

### Navigate to Project Folder

```bash
cd SmartVision-AI
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open in Browser

```bash
http://127.0.0.1:5000
```

---

## How It Works

1. The webcam captures live video frames.
2. OpenCV processes each frame for face detection.
3. Detected faces are highlighted in real time.
4. Attendance records are generated automatically.
5. Attendance data is stored in CSV format.
6. Flask displays the live stream and attendance dashboard.

---

## Future Enhancements

- Face recognition authentication
- RFID integration
- MySQL database integration
- Admin analytics dashboard
- Cloud storage support
- Mobile notification system
- Multi-user authentication
- AI-based monitoring analytics

---

## Learning Outcomes

This project helped in understanding:

- Computer Vision fundamentals
- Real-time video processing
- Flask web application development
- Frontend and backend integration
- Attendance automation systems
- GitHub project management
- Structured software development workflow

---

## GitHub Repository

GitHub Link:
https://github.com/MdSamsudeen07/SmartVision-AI

---

## Author

Mohamed Samsudeen

LinkedIn:
https://www.linkedin.com/in/mohamed-samsu

GitHub:
https://github.com/MdSamsudeen07

---

## License

This project is developed for educational and learning purposes.