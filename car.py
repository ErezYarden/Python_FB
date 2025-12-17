class Car:

    wheels = 4      # Class Variable - Meaning For all instances of this class

    def __init__(self, make, model, year, color):
        self.make = make        # Instance Variable
        self.model = model      # Instance Variable
        self.year = year        # Instance Variable
        self.color = color      # Instance Variable

    def drive(self):
        print("This " + self.model + " is driving")

    def stop(self):
        print("This " + self.model + " is stopped")