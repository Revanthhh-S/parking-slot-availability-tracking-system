ROWS = 4
COLS = 5
TOTAL_SLOTS = ROWS * COLS

# Initialize parking array
slots = []

for i in range(TOTAL_SLOTS):
    slot = {
        "id": i + 1,
        "status": "free",
        "vehicle": None
    }
    slots.append(slot)


# Find free slot using linear search
def find_free_slot():
    for i in range(TOTAL_SLOTS):
        if slots[i]["status"] == "free":
            return i
    return -1


# Park vehicle
def park_vehicle(vehicle_no):
    idx = find_free_slot()

    if idx == -1:
        print("Parking Full")
    else:
        slots[idx]["status"] = "occupied"
        slots[idx]["vehicle"] = vehicle_no
        print(f"Vehicle {vehicle_no} parked at Slot {slots[idx]['id']}")


# Remove vehicle
def remove_vehicle(vehicle_no):
    for i in range(TOTAL_SLOTS):
        if slots[i]["vehicle"] == vehicle_no:
            slots[i]["status"] = "free"
            slots[i]["vehicle"] = None
            print(f"Vehicle {vehicle_no} exited from Slot {slots[i]['id']}")
            return

    print("Vehicle not found")


# Display parking layout (2D view)
def display_layout():

    print("\nParking Layout\n")

    for r in range(ROWS):
        for c in range(COLS):

            index = r * COLS + c

            if slots[index]["status"] == "free":
                print("[FREE]", end=" ")
            else:
                print("[OCC ]", end=" ")

        print()


park_vehicle("TN38AB1234")
park_vehicle("TN38XY5678")
park_vehicle("TN38CD9999")

display_layout()

remove_vehicle("TN38XY5678")

display_layout()