from datetime import datetime
import math

def enqueue(queue, front, rear, MAX, vehicle):
    if rear == MAX - 1:
        print("Queue Full")
        return queue, front, rear

    if front == -1:
        front = 0

    rear += 1
    queue[rear] = vehicle
    return queue, front, rear


def dequeue(queue, front, rear):
    if front == -1 or front > rear:
        return None, queue, front, rear

    v = queue[front]
    front += 1
    return v, queue, front, rear

def push(stack, top, vehicle):
    if top == len(stack) - 1:
        print("History Full")
        return stack, top

    top += 1
    stack[top] = vehicle
    return stack, top


def pop(stack, top):
    if top == -1:
        print("History Empty")
        return None, stack, top

    v = stack[top]
    top -= 1
    return v, stack, top


def display_stack(stack, top):
    print("\n--- Parking History (Stack) ---")

    if top == -1:
        print("No history")
        return

    for i in range(top, -1, -1):
        v = stack[i]
        print(v["vehicle_no"], "-", v["entry_time"].strftime("%H:%M:%S"))

def search(parking, MAX, vehicle_no):
    for i in range(MAX):
        if parking[i] != None:
            if parking[i]["vehicle_no"] == vehicle_no:
                return i
    return None
    
def park(parking, queue, front, rear, stack, top, MAX):
    vehicle_no = input("Enter Vehicle Number: ")

    for i in range(MAX):
        if parking[i] == None:

            vehicle = {
                "vehicle_no": vehicle_no,
                "entry_time": datetime.now(),
                "slot": i
            }

            parking[i] = vehicle

            # push to history
            stack, top = push(stack, top, vehicle)

            print("Parked at slot", i)
            return parking, queue, front, rear, stack, top

    print("Parking Full → Added to Queue")

    vehicle = {
        "vehicle_no": vehicle_no,
        "entry_time": datetime.now(),
        "slot": None
    }

    queue, front, rear = enqueue(queue, front, rear, MAX, vehicle)
    return parking, queue, front, rear, stack, top

def remove(parking, queue, front, rear, MAX):
    vehicle_no = input("Enter Vehicle Number to Remove: ")

    pos = search(parking, MAX, vehicle_no)

    if pos == None:
        print("Vehicle Not Found")
        return parking, queue, front, rear

    data = parking[pos]

    exit_time = datetime.now()
    entry_time = data["entry_time"]

    duration = exit_time - entry_time

    # cost
    total_seconds = duration.total_seconds()
    hours = math.ceil(total_seconds / 3600)
    cost = hours * 20

    print("\n===== BILL =====")
    print("Vehicle No :", data["vehicle_no"])
    print("Entry Time :", entry_time.strftime("%H:%M:%S"))
    print("Exit Time  :", exit_time.strftime("%H:%M:%S"))
    print("Duration   :", duration)
    print("Cost (₹)   :", cost)
    print("================")

    parking[pos] = None

    # fill from queue
    v, queue, front, rear = dequeue(queue, front, rear)

    if v != None:
        v["slot"] = pos
        v["entry_time"] = datetime.now()
        parking[pos] = v
        print(v["vehicle_no"], "moved from queue")

    return parking, queue, front, rear

def display(parking, MAX, cols):
    print("\n--- Parking Layout ---")

    rows = (MAX + cols - 1) // cols
    index = 0

    for i in range(rows):
        for j in range(cols):
            if index < MAX:
                if parking[index] == None:
                    print(f"[{index}:EMPTY]", end=" ")
                else:
                    v = parking[index]
                    t = v["entry_time"].strftime("%H:%M")
                    print(f"[{index}:{v['vehicle_no']}|{t}]", end=" ")
                index += 1
        print()
        
def main():
    MAX = int(input("Enter total parking slots: "))
    cols = int(input("Enter number of columns: "))

    parking = [None] * MAX
    queue = [None] * MAX
    stack = [None] * MAX

    front = -1
    rear = -1
    top = -1

    while True:
        print("\n===== PARKING SYSTEM =====")
        print("1. Park Vehicle")
        print("2. Remove Vehicle")
        print("3. Search Vehicle")
        print("4. Display Parking")
        print("5. View History (Stack)")
        print("6. Pop Last History")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            parking, queue, front, rear, stack, top = park(
                parking, queue, front, rear, stack, top, MAX
            )

        elif choice == "2":
            parking, queue, front, rear = remove(
                parking, queue, front, rear, MAX
            )

        elif choice == "3":
            v = input("Enter Vehicle Number: ")
            pos = search(parking, MAX, v)

            if pos == None:
                print("Not Found")
            else:
                data = parking[pos]
                print("\nVehicle Found!")
                print("Vehicle No :", data["vehicle_no"])
                print("Entry Time :", data["entry_time"].strftime("%H:%M:%S"))
                print("Slot       :", pos)

        elif choice == "4":
            display(parking, MAX, cols)

        elif choice == "5":
            display_stack(stack, top)

        elif choice == "6":
            v, stack, top = pop(stack, top)
            if v != None:
                print("Popped:", v["vehicle_no"])

        elif choice == "7":
            break

        else:
            print("Invalid choice")
main()
