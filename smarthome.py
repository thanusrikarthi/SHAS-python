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




class airconditioner(smartdevice):
    def __init__(self, device_id, room, power):
        super().__init__(device_id, room, power)
        self.temp = 24

    def turn_on(self):
        self.status = "ON"
        print("airconditioner is turned ON")

    def turn_off(self):
        self.status = "OFF"
        print("airconditioner is turned OFF")

    def get_status(self):
        return self.status  


count = 101
details = {}

# DEVICE REGISTRATIO
while True:
    device_id = "D" + str(count)

    print("\n--- DEVICE REGISTRATION ---")
    device = input("Select device:\n1. Light\n2. Fan\n3. AC\nEnter choice: ")

    room = input("Enter room name: ")
    power = int(input("Enter power rating: "))

    if device == '1':
        l = light(device_id, room, power)
        details[device_id] = l
        count += 1
        print("Device registered successfully!")

        with open("devices.txt", "a") as file:
            file.write(f"{device_id}|{room}|LIGHT|{power}|OFF|BRIGHTNESS=40\n")

    elif device == '2':
        f = fan(device_id, room, power)
        details[device_id] = f
        count += 1
        print("Device registered successfully!")

        with open("devices.txt", "a") as file:
            file.write(f"{device_id}|{room}|FAN|{power}|OFF|SPEED=1\n")

    elif device == '3':
        a = airconditioner(device_id, room, power)
        details[device_id] = a
        count += 1
        print("Device registered successfully!")

        with open("devices.txt", "a") as file:
            file.write(f"{device_id}|{room}|AC|{power}|OFF|TEMP=24\n")

    else:
        print("Invalid choice")
        continue

    print("Device ID:", device_id)

    choice = input("Do you want to add another device? (yes/no): ")

    if choice.lower() == 'no':
        break


# DEVICE ON/OFF CONTROL
while True:
    device_id = input("\nEnter device ID to control (or 'exit' to stop): ")

    if device_id.lower() == 'exit':
        break

    if device_id in details:
        device = details[device_id]

        choice = input("Turn ON or OFF: ")

        if choice.lower() == 'on':
            device.turn_on()

        elif choice.lower() == 'off':
            device.turn_off()

        else:
            print("Invalid choice")
            continue

        print("Current status:", device.get_status())

        # CHANGE DEVICE SETTINGS
        if isinstance(device, light):
            device.brightness = int(input("Enter brightness: "))

        elif isinstance(device, fan):
            device.speed = int(input("Enter fan speed: "))

        elif isinstance(device, airconditioner):
            device.temp = int(input("Enter AC temperature: "))

    else:
        print("Invalid device ID")

    hours = float(input("Enter hours used: "))

    units = (device.power * hours) / 1000

    from datetime import date

    today = date.today().strftime("%d-%m-%Y")

    with open("usage.txt", "a") as file:
        file.write(f"{device_id}|{today}|{hours}|{units:.3f}\n")

    print("Energy consumed:", units, "kWh")