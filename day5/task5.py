class Temperature:
    def __init__(self, celsius=0):
        self.celsius = celsius # uses setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero -273.15C")
        self._celsius = value

    @property
    def kelvin(self): # read-only
        return self._celsius + 273.15

t = Temperature(25)
print("Celsius:", t.celsius)
print("Kelvin:", t.kelvin)
# t.celsius = -300 # would raise ValueError