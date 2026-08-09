class robot:
    def _init_(self,name,type,battery,speed):
        self.name=name
        self.type=type
        self.battery=battery
        self.speed=speed
    def display(self):
        print(f"robot name:{self.name}")
        print(f"robot type:{self.type}")
        print(f"robot battery:{self.battery}")
        print(f"robot speed:{self.speed}")
    def move(self):
        print(f"{self.name} is moving at speed {self.speed}")
    def stop(self):
        print(f"{self.name} has stopped moving")
robot1=robot("optimus","humanoid","80%",10)
robot1.display()
robot1.move()
robot1.stop()
