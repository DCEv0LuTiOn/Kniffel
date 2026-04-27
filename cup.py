class Cup:

    def __init__(self):
        pass

    

    def shuffle(dice_list: list[Dice]):
        pass


    @property
    def attempts(self):
        return self.attempts

    @attempts.setter
    def attempts(self, value):
        if value < 0:
            raise ValueError("")
        self.attempts = value

    @property
    def dice_out_of_list(self):
        return self.dice_out_of_list

    @dice_out_of_list.setter
    def dice_out_of_list(self, value):
        self.dice_out_of_list = value

    @property
    def dice_list(self):
        return self.dice_list

    @dice_list.setter
    def dice_list(self, value):

        self.dice_list = value
