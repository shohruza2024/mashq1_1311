class Car:
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model
        self.__speed = 0  # maxfiy atribut

    def accelerate(self, value):
        self.__speed += value
        print(f"Tezlik oshirildi: {self.__speed} km/h")

    def brake(self, value):
        self.__speed = max(0, self.__speed - value)
        print(f"Tormoz bosildi: {self.__speed} km/h")

    def get_speed(self):
        return self.__speed


class CarControlSystem:
    def __init__(self, car):
        self.car = car

    def monitor_speed(self):
        speed = self.car.get_speed()
        if speed > 200:
            print("⚠️ Ogohlantirish: Tezlik 200 km/h dan oshdi! Xavfli!")
        else:
            print(f"Hozirgi tezlik: {speed} km/h")

car1 = Car("BMW", "M5")
control = CarControlSystem(car1)

car1.accelerate(120)
control.monitor_speed()

car1.accelerate(90)
control.monitor_speed()

car1.brake(50)
control.monitor_speed()
