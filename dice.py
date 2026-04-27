class Dice:


    def __init__(self):
        
        pass
        
    @property
    def value(self):
        return self.value

    @value.setter
    def value(self, value):
        if value < 0:
            raise ValueError("")
        self.value = value


    @property
    def color(self):
        return self.color

    @color.setter
    def color(self, value):
        self.color = value

    @property
    def size(self):
        return self.size

    @size.setter
    def size(self, value):
        if value < 0:
            raise ValueError("")
        self.size = value

    @property
    def pos(self):
        return self.pos

    @pos.setter
    def pos(self, value):
        if value < 0:
            raise ValueError("")
        self.pos = value

    @property
    def out(self):
        return self.out

    @out.setter
    def out(self, value):
        self.out = value

