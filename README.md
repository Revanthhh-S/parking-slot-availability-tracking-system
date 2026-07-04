# Parking Slot Availability Tracking System

A Python-based parking slot management system that tracks parking slot occupancy, allocates available slots to incoming vehicles, and updates slot availability when vehicles exit.

---

## Overview

This project simulates a parking lot management system using a two-dimensional parking layout. Each parking slot is represented as a data structure containing its slot ID, occupancy status, and parked vehicle information.

The system automatically allocates the first available parking slot using **Linear Search** and updates the parking layout whenever a vehicle enters or exits.

---

## Features

- Automatic parking slot allocation
- Vehicle entry management
- Vehicle exit management
- Parking availability tracking
- Two-dimensional parking layout visualization
- Linear Search for slot allocation

---

## Parking Configuration

- Parking Rows: **4**
- Parking Columns: **5**
- Total Parking Slots: **20**

Each parking slot stores:

- Slot ID
- Occupancy Status
- Vehicle Number

---

## Algorithm

### Parking Allocation

1. Search for the first available parking slot.
2. Mark the slot as occupied.
3. Store the vehicle number.
4. Display the allocated slot.

### Vehicle Exit

1. Search for the entered vehicle number.
2. Mark the slot as free.
3. Remove the stored vehicle information.
4. Update the parking layout.

---

## Workflow

1. Initialize the parking lot.
2. Add incoming vehicles.
3. Allocate the first available slot.
4. Display the parking layout.
5. Remove vehicles when they exit.
6. Update the parking status.

---

## Sample Output

### Vehicle Entry

```
Vehicle TN38AB1234 parked at Slot 1
Vehicle TN38XY5678 parked at Slot 2
Vehicle TN38CD9999 parked at Slot 3
```

### Parking Layout

```
[OCC ] [OCC ] [OCC ] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
```

### Vehicle Exit

```
Vehicle TN38XY5678 exited from Slot 2
```

### Updated Parking Layout

```
[OCC ] [FREE] [OCC ] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
```

---

## Technologies Used

- Python
- Lists
- Dictionaries
- Linear Search
- Console-based Interface

---

## Repository Structure

```text
parking-slot-availability-tracking-system/
│
├── ParkingSlotTrackingSystem.py
├── Parking_Slot_Tracking_Report.pdf
└── README.md
```

---

## Applications

- Smart Parking Systems
- Parking Management
- Vehicle Tracking
- Educational Data Structures Project
- Traffic Management Systems

---

## Future Improvements

- Graphical User Interface (GUI)
- Database Integration
- Online Slot Reservation
- Vehicle Entry and Exit Logs
- QR Code-Based Parking
- IoT Sensor Integration
- Real-Time Parking Dashboard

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

⭐ If you found this project useful, consider giving it a star.# Parking Slot Availability Tracking System

A Python-based parking slot management system that tracks parking slot occupancy, allocates available slots to incoming vehicles, and updates slot availability when vehicles exit.

---

## Overview

This project simulates a parking lot management system using a two-dimensional parking layout. Each parking slot is represented as a data structure containing its slot ID, occupancy status, and parked vehicle information.

The system automatically allocates the first available parking slot using **Linear Search** and updates the parking layout whenever a vehicle enters or exits.

---

## Features

- Automatic parking slot allocation
- Vehicle entry management
- Vehicle exit management
- Parking availability tracking
- Two-dimensional parking layout visualization
- Linear Search for slot allocation

---

## Parking Configuration

- Parking Rows: **4**
- Parking Columns: **5**
- Total Parking Slots: **20**

Each parking slot stores:

- Slot ID
- Occupancy Status
- Vehicle Number

---

## Algorithm

### Parking Allocation

1. Search for the first available parking slot.
2. Mark the slot as occupied.
3. Store the vehicle number.
4. Display the allocated slot.

### Vehicle Exit

1. Search for the entered vehicle number.
2. Mark the slot as free.
3. Remove the stored vehicle information.
4. Update the parking layout.

---

## Workflow

1. Initialize the parking lot.
2. Add incoming vehicles.
3. Allocate the first available slot.
4. Display the parking layout.
5. Remove vehicles when they exit.
6. Update the parking status.

---

## Sample Output

### Vehicle Entry

```
Vehicle TN38AB1234 parked at Slot 1
Vehicle TN38XY5678 parked at Slot 2
Vehicle TN38CD9999 parked at Slot 3
```

### Parking Layout

```
[OCC ] [OCC ] [OCC ] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
```

### Vehicle Exit

```
Vehicle TN38XY5678 exited from Slot 2
```

### Updated Parking Layout

```
[OCC ] [FREE] [OCC ] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
[FREE] [FREE] [FREE] [FREE] [FREE]
```

---

## Technologies Used

- Python
- Lists
- Dictionaries
- Linear Search
- Console-based Interface

---

## Repository Structure

```text
parking-slot-availability-tracking-system/
│
├── ParkingSlotTrackingSystem.py
├── Parking_Slot_Tracking_Report.pdf
└── README.md
```

---

## Applications

- Smart Parking Systems
- Parking Management
- Vehicle Tracking
- Educational Data Structures Project
- Traffic Management Systems

---

## Future Improvements

- Graphical User Interface (GUI)
- Database Integration
- Online Slot Reservation
- Vehicle Entry and Exit Logs
- QR Code-Based Parking
- IoT Sensor Integration
- Real-Time Parking Dashboard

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
