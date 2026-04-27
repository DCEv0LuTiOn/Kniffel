class ScoreCard:

    


    def get_bonus():
        pass

    def update_score():
        pass


    @property
    def upper_score(self):
        return self.upper_score

    @upper_score.setter
    def upper_score(self, value):
        if value < 0:
            raise ValueError("")
        self.upper_score = value

    @property
    def lower_score(self):
        return self.upper_score

    @lower_score.setter
    def lower_score(self, value):
        if value < 0:
            raise ValueError("")
        self.lower_score = value

    