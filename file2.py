class vehcle:
    def __init__( self, speed , milage ):
        self.speed=speed
        self.milage=milage


anything = vehcle(0,100)
print("max speed is", anything.speed)
print("max milage is",anything.milage)