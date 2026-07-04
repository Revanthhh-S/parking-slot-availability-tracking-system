# Smart Parking Slot Availability Tracking System

A Python-based Smart Parking Management System that manages vehicle parking, tracks slot availability, maintains parking history, handles waiting vehicles using a queue, and automatically calculates parking charges based on vehicle parking duration.

---

## Overview

This project simulates a smart parking management system using fundamental data structures such as **Arrays, Queues, Stacks, Dictionaries, and Linear Search**. The system efficiently allocates parking slots, manages waiting vehicles when the parking area is full, records parking history, and generates billing information based on parking duration.

The project demonstrates the practical application of Data Structures and Algorithms (DSA) in solving real-world parking management problems.

---

## Features

- Automatic parking slot allocation
- Dynamic parking layout visualization
- Vehicle search using Linear Search
- Waiting queue management using Queue
- Parking history management using Stack
- Automatic parking fee calculation
- Entry and exit time tracking
- Vehicle billing system
- Console-based interactive menu

---

## Data Structures Used

| Data Structure | Purpose |
|---------------|---------|
| Array | Parking slot storage |
| Queue | Waiting vehicles when parking is full |
| Stack | Parking history |
| Dictionary | Vehicle information |
| Linear Search | Vehicle lookup |

---

## System Workflow

1. Initialize parking slots.
2. Park incoming vehicles.
3. Allocate the first available parking slot.
4. Add vehicles to the waiting queue if parking is full.
5. Search vehicles using vehicle number.
6. Calculate parking charges during exit.
7. Move waiting vehicles into newly available slots.
8. Store parking history.
9. Display the parking layout.

---

## Parking Charge Calculation

The parking fee is calculated using:

```
Parking Cost = Number of Hours × ₹20
```

Partial hours are rounded up to the next full hour.

Example:

```
1 hour 10 minutes → ₹40
2 hours 5 minutes → ₹60
```

---

## Sample Menu

```
===== PARKING SYSTEM =====

1. Park Vehicle
2. Remove Vehicle
3. Search Vehicle
4. Display Parking
5. View History
6. Pop Last History
7. Exit
```

---

## Technologies Used

- Python
- datetime
- math
- Arrays
- Queue
- Stack
- Dictionaries

---

## Repository Structure

```text
parking-slot-availability-tracking-system/
│
├── SmartParkingSystem.py
├── Smart_Parking_System_Report.pdf
└── README.md
```

---

## Applications

- Smart Parking Systems
- Shopping Malls
- Office Buildings
- Airports
- Hospitals
- University Campuses
- Traffic Management

---

## Future Improvements

- Graphical User Interface (GUI)
- Database Integration
- QR Code Parking
- RFID Vehicle Detection
- IoT Sensor Integration
- Mobile Application
- Real-Time Parking Dashboard
- Online Slot Reservation

---

## References

1. Python Documentation
2. Data Structures and Algorithms
3. Smart Parking System Research Papers

---

## Author

**Revanth S**

B.Tech Artificial Intelligence & Data Science

Amrita Vishwa Vidyapeetham

---

⭐ If you found this project useful, consider giving it a star.
