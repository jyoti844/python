class Car:
    total_car = 0
    def __int__(self, brand, model):
        self.__brand = brand  #private
        self.__model = model
        Car.total_car +=1
    
    def get_brand(self):
        return self.__brand + "!"

    def full_name(self):
         return f"{self.__brand} {self.__model}"
    
    def fuel_type(self):
        return "Petrol or Diesel"
     
    @staticmethod
    def general_description():
        return "Cars are means of transport"
    
    @property 
    def model(self):
        return self.__model
    

class ElectricCar(Car):
    def __init__(self,brand, model, battry_Size):
        super().__init__(brand, model )
        self.battry_size = battry_Size
       
    def fuel_type(self):
       return "Electric charge"
        

my_tesla = ElectricCar("Tesla", "Model S", "85KWh")
#print(isinstance(my_tesla,Car))
#print(isinstance(my_tesla, ElectricCar))
#print(my_tesla.get_brand())
#print(my_tesla.fuel_type())


#my_car = Car("Tata", "Safari")
#  my_car.model = "City"
##print(my_car.fuel_type())
#print(my_car.general_description())

#object se agr access krna hai to self ki need nhi hai  or yah  @staticmethod keyword use hoga
#print(Car.general_description())
#print(my_car.model)

#print(Car.total_car)



#my_car = Car("Toyota", "Corolla")
#print(my_car.brand)
#print(my_car.model)
#print(my_car.full_name())


#my_new_car = Car("Tata", "Safari")
#print(my_new_car.brand)
#print(my_new_car.model)





class Battery:
    def battery_info(Self):
        return "This is battery"

class Engine:
    def engine_info(self):
        return "This is engine"

class ElectricCar2(Battery, Engine, Car):
    pass


my_new_tesla = ElectricCar2("Tesla", "Model S ")
print(my_new_tesla.engine_info())
print(my_new_tesla.battery_info())
