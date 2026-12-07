# Create a class named as Dog

class dog:
    def __init__(self,name,breed):
     self.name = name
     self.breed = breed

    def getdoginfo(self):
        print(f" the dog name is {self.name} and it is of breed {self.breed}")


# Send its name and breed as parameters to object and print . 
# Create 5 objects of dog class and print values .

dog_1 = dog("max","labrador")
dog_1.getdoginfo()

dog_2 = dog("sammy","german shepherd")
dog_2.getdoginfo()

dog_3 = dog("max","beagle")
dog_3.getdoginfo()

dog_4 = dog("shampoo","poodle")
dog_4.getdoginfo()   

dog_5 = dog("tommy","gloden retriever")
dog_5.getdoginfo()

# 2. Create a class Car . Initialize its attributes - name, brand, color, year 
#  Print all details and if year is less than 2000 print “ {car name } should go in scrap 

class car:
   def __init__(self,name,brand,color,year):
      self.name = name
      self.brand = brand
      self.color = color
      self.year = year

   def getinfo(self):
      print(f"your name is {self.name }and your Car is is of brand{self.brand} and its year is {self.year} it color is {self.color}")

      if self.year <=2000:
         print(f"your car is not maintained need to go to scrap")
      else:
         print(f"your car is perfect")


car_1 =  car("abc","audi","black",2000)
car_1.getinfo()

car_2 = car("pqr","bmw","silver",2024)
car_2.getinfo()
      