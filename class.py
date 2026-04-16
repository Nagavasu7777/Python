class mobile:
    def __init__(self,brand,battery,ram,camera,price):

     self.brand = brand
     self.battery = battery
     self.ram = ram
     self.camera = camera
     self.price = price

    def display(self):
        print("brand: ",self.brand)
        print("battery: ", self.battery)
        print("ram" ,self.ram)
        print("camera" , self.camera)
        print("price ",self.price)
        print("____________")
obj=mobile("apple","4000","32","32mp","20000")
obj.display()     
obj=mobile("vivo","5000","32","32mp","20000")
obj.display()        

