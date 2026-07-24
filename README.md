# 🌤️ Real-Time Weather & Currency Data Fetcher

A menu-driven Python application that fetches real-time weather information and currency exchange rates using public APIs. The application also allows users to save the latest fetched result into a JSON file and view previously saved data.

---

## 📚 Course Information

**Course Name:** Full Stack Web Development with Python, Django, React & AI

**Platform:** Ostad

---

## 📌 Project Objective

The objective of this project is to demonstrate the practical implementation of Python programming concepts by integrating real-time APIs, JSON handling, file handling, HTTP requests, functions, loops, conditional statements, and exception handling.

---

## 🚀 Features

- 🌤️ Current Weather Information
- 💱 Currency Exchange Rate
- 💾 Save Latest Result to JSON File
- 📂 View Previously Saved Data
- 📅 Current Date & Time
- 🛡️ Exception Handling
- 📄 JSON File Handling
- 🌐 Public API Integration

---

## 📋 Program Menu

```text
========== Data Fetcher ==========
1. Current Weather
2. Currency Exchange Rate
3. Save Result to JSON File
4. View Previous Saved Data
5. Exit
==================================
```

---

## 🌤️ Weather Information

The program displays:

- City Name
- Temperature
- Humidity
- Wind Speed
- Weather Condition
- Date & Time

Example

```text
------ Weather Report ------

City: Dhaka
Temperature: 31°C
Humidity: 74%
Wind Speed: 12 km/h
Condition: Cloudy

Fetched At:
22-07-2026 10:30 PM

----------------------------
```

---

## 💱 Currency Exchange Rate

Example

```text
Base Currency:
USD

Target Currency:
BDT

1 USD = 122.45 BDT

Fetched At:
22-07-2026 10:31 PM
```

---

## 💾 JSON Output Example

### Weather

```json
{
    "type": "weather",
    "city": "Dhaka",
    "temperature": 31,
    "humidity": 74,
    "condition": "Cloudy",
    "time": "2026-07-22 22:30:10"
}
```

### Currency

```json
{
    "type": "currency",
    "base": "USD",
    "target": "BDT",
    "rate": 122.45,
    "time": "2026-07-22 22:31:50"
}
```

---

## 🛠 Technologies Used

- Python 3
- Requests Library
- JSON Module
- Datetime Module
- OS Module
- Public REST APIs

---

## 🌐 APIs Used

### Weather API

https://wttr.in/{city}?format=j1

### Currency API

https://open.er-api.com/v6/latest/{base}

---

## 📂 Project Structure

```text
real-time-weather-currency-data-fetcher/
│
├── data_fetcher.py
├── data.json
├── README.md
└── .gitignore
```

---



## ▶️ How to Run

### 1. Install the required package

```bash
python -m pip install requests
```

### 2. Run the program

```bash
python data_fetcher.py
```

## 👨‍💻 Developed By

**MD. Ripon Miah**

---

## 🎓 Course

**Full Stack Web Development with Python, Django, React & AI**

**Platform:** Ostad

---

## 📄 Project Type

Python API Integration Project

---

## ⭐ Acknowledgement

This project was developed as part of the **Full Stack Web Development with Python, Django, React & AI** course on **Ostad** to practice Python programming, API integration, JSON handling, file handling, and error handling.

---

## 🙏 Thank You

Thank you for visiting this repository.

If you found this project useful, feel free to ⭐ star this repository.
