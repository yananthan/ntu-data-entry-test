class Car:
    #Task 1
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def describe_car(self):
        print(f"Year:{self.year}, Make:{self.make}, Model:{self.model}")

if __name__ == "__main__":
    #Task 2
    car1 = Car("Toyota", "Corolla", 2020)
    print("Describe my car:")
    car1.describe_car()

   