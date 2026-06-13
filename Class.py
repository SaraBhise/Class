class vegetable:

    #costructor
    def __init__(self, name, colour):
        self.name = name
        self.colour = colour

# Objact Creeation
tomato = vegetable('Tomato','Red')
#Calling Function
print(tomato.name)
print(tomato.colour)