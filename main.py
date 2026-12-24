
from datetime import date


# PARENT CLASS
class smartdevice:
    def __init__(self, device_id, room, power):
        self.device_id = device_id
        self.room = room
        self.power = power
        self.status = "OFF"

    def turn_on(self):
        self.status = "ON"

    def turn_off(self):
        self.status = "OFF"

    def get_status(self):
        return self.status


# CHILD CLASS - LIGHT
class light(smartdevice):
    def __init__(self, device_id, room, power):
        super().__init__(device_id, room, power)
        self.brightness = 40

    def turn_on(self):
        self.status = "ON"
        print("Light is turned ON")

    def turn_off(self):
        self.status = "OFF"
        print("Light is turned OFF")

    def get_status(self):
        return self.status


# CHILD CLASS - FAN
class fan(smartdevice):
    def __init__(self, device_id, room, power):
        super().__init__(device_id, room, power)
        self.speed = 1

    def turn_on(self):
        self.status = "ON"
        print("Fan is turned ON")

    def turn_off(self):
        self.status = "OFF"
        print("Fan is turned OFF")

    def get_status(self):
        return self.status


# CHILD CLASS - AIR CONDITIONER
class airconditioner(smartdevice):
    def __init__(self, device_id, room, power):
        super().__init__(device_id, room, power)
        self.temp = 24

    def turn_on(self):
        self.status = "ON"
        print("Air Conditioner is turned ON")

    def turn_off(self):
        self.status = "OFF"
        print("Air Conditioner is turned OFF")

    def get_status(self):
        return self.status


count = 101
details = {}


# LOAD PREVIOUSLY REGISTERED DEVICES
def load_devices():
    global count

    try:
        with open("devices.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) != 6:
                    continue

                device_id, room, device_type, power, status, setting = data

                power = int(power)

                if device_type == "LIGHT":
                    obj = light(device_id, room, power)
                    obj.brightness = int(setting.split("=")[1])

                elif device_type == "FAN":
                    obj = fan(device_id, room, power)
                    obj.speed = int(setting.split("=")[1])

                elif device_type == "AC":
                    obj = airconditioner(device_id, room, power)
                    obj.temp = int(setting.split("=")[1])

                else:
                    continue

                obj.status = status
                details[device_id] = obj

                # Find the next available device ID
                number = int(device_id[1:])

                if number >= count:
                    count = number + 1

    except FileNotFoundError:
        pass


# DEVICE REGISTRATION
def add_device():
    global count

    device_id = "D" + str(count)

    print("\n--- DEVICE REGISTRATION ---")
    device = input("1. Light\n2. Fan\n3. AC\nEnter choice: ")

    if device not in ['1', '2', '3']:
        print("Invalid choice")
        return

    room = input("Enter room name: ")
    power = int(input("Enter power rating: "))

    if device == '1':
        obj = light(device_id, room, power)
        device_type = "LIGHT"
        setting = "BRIGHTNESS=40"

    elif device == '2':
        obj = fan(device_id, room, power)
        device_type = "FAN"
        setting = "SPEED=1"

    else:
        obj = airconditioner(device_id, room, power)
        device_type = "AC"
        setting = "TEMP=24"

    details[device_id] = obj

    with open("devices.txt", "a") as file:
        file.write(
            f"{device_id}|{room}|{device_type}|{power}|OFF|{setting}\n"
        )

    # Create an initial zero usage record
    today = date.today().strftime("%d-%m-%Y")

    with open("usage.txt", "a") as file:
        file.write(f"{device_id}|{today}|0|0.000\n")

    count += 1

    print("Device registered successfully!")
    print("Device ID:", device_id)


# DEVICE ON/OFF CONTROL
def control_device():
    device_id = input("Enter device ID: ")

    if device_id not in details:
        print("Invalid device ID")
        return

    device = details[device_id]

    choice = input("Turn ON or OFF: ").lower()

    if choice == "on":
        device.turn_on()

    elif choice == "off":
        device.turn_off()

        hours = float(input("Enter hours used: "))

        if hours < 0:
            print("Hours cannot be negative")
            return

        units = (device.power * hours) / 1000
        today = date.today().strftime("%d-%m-%Y")

        with open("usage.txt", "a") as file:
            file.write(
                f"{device_id}|{today}|{hours}|{units:.3f}\n"
            )

        print("Energy consumed:", units, "kWh")

    else:
        print("Invalid choice")
        return

    print("Current status:", device.get_status())


# CHANGE DEVICE SETTINGS
def change_settings():
    device_id = input("Enter device ID: ")
    value =0

    if device_id not in details:
        print("Invalid device ID")
        return

    device = details[device_id]

    if isinstance(device, light):
        device.brightness = int(input("Enter brightness: "))
        setting = "BRIGHTNESS"
        value = device.brightness

    elif isinstance(device, fan):
        device.speed = int(input("Enter fan speed: "))
        setting = "SPEED"
        value = device.speed

    elif isinstance(device, airconditioner):
        device.temp = int(input("Enter AC temperature: "))
        setting = "TEMP"
        value = device.temp

    with open("settings.txt", "a") as file:
        file.write(f"{device_id}|{setting}|{value}\n")

    print("Settings updated successfully!")



# DISPLAY DEVICES GROUPED BY ROOM
def view_devices():
    if not details:
        print("No devices registered")
        return

    rooms = {}

    for device_id, device in details.items():
        if device.room not in rooms:
            rooms[device.room] = []

        rooms[device.room].append(device)

    for room, devices in rooms.items():
        print("\n---", room.upper(), "---")

        for device in devices:
            if isinstance(device, light):
                device_type = "Light"
            elif isinstance(device, fan):
                device_type = "Fan"
            else:
                device_type = "AC"

            print(
                device.device_id,
                "|", device_type,
                "| Power:", device.power, "W",
                "| Status:", device.get_status()
            )



# ENERGY REPORT - INDIVIDUAL AND OVERALL
def energy_report():

    device_id = input("Enter device ID: ")

    if device_id not in details:
        print("Device not registered")
        return

    total_hours = 0
    total_units = 0

    overall_hours = 0
    overall_units = 0

    try:
        with open("usage.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:

                    hours = float(data[2])
                    units = float(data[3])

                    # Individual device calculation
                    if data[0] == device_id:
                        total_hours += hours
                        total_units += units

                    # Overall calculation
                    overall_hours += hours
                    overall_units += units

    except FileNotFoundError:
        pass

    rate = 2

    # INDIVIDUAL REPORT
    print("\n--- INDIVIDUAL ENERGY REPORT ---")
    print("Device ID:", device_id)
    print("Total hours used:", round(total_hours, 2))
    print("Total energy consumed:", round(total_units, 3), "kWh")
    print("Estimated electricity cost: ₹", round(total_units * rate, 2))

    # OVERALL REPORT
    print("\n--- OVERALL ENERGY REPORT ---")
    print("Total hours used:", round(overall_hours, 2))
    print("Total energy consumed:", round(overall_units, 3), "kWh")
    print("Electricity rate: ₹", rate)
    print("Total electricity cost: ₹", round(overall_units * rate, 2))


# LOAD DEVICES WHEN PROGRAM STARTS
load_devices()


# MAIN MENU
while True:
    print("\n===== SMART HOME AUTOMATION SYSTEM =====")
    print("1. Add device")
    print("2. Turn ON/OFF device")
    print("3. Change settings")
    print("4. View devices")
    print("5. Energy report")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_device()

    elif choice == '2':
        control_device()

    elif choice == '3':
        change_settings()

    elif choice == '4':
        view_devices()

    elif choice == '5':
        energy_report()

    elif choice == '0':
        print("Exiting Smart Home Automation System")
        break

    else:
        print("Invalid choice")
