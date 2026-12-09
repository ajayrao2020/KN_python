class Phone:
    def __init__(self):
        self._volume = 5

    @property
    def volume(self):               # Getter
        return self._volume

    @volume.setter
    def volume(self, new_volume):   # Setter
        self._volume = new_volume


phone = Phone()

print(phone.volume)  # Getter runs and prints 5
phone.volume = 8     # Setter runs and saves 8
print(phone.volume)  # Getter runs and prints 8