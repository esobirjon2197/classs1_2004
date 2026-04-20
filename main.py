# 21-m
class MusicPlayer:
    def __init__(self, song):
        self.song = song

    def play(self):
        print(f"{self.song} chalinyapti")

    def stop(self):
        print("To‘xtatildi")


# 22-m
class Fan:
    def __init__(self, speed):
        self.speed = speed

    def increase(self):
        print("Tezlik oshdi")

    def decrease(self):
        print("Tezlik kamaydi")


# 23-m
class TV:
    def __init__(self, channel):
        self.channel = channel

    def next_channel(self):
        print("Keyingi kanal")

    def prev_channel(self):
        print("Oldingi kanal")


# 24-m
class ShopItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"{self.name} - {self.price} so'm")

    def discount(self):
        print("Chegirma qo‘llandi")


# 25-m
class Alarm:
    def __init__(self, time):
        self.time = time

    def set_alarm(self):
        print(f"Alarm {self.time} ga o‘rnatildi")

    def ring(self):
        print("Jiring!!!")
