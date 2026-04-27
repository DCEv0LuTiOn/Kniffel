import pygame
import player.Player

class Game:


    def running():
        pass 

    def check_win() -> bool:
        pass

    def quit():
        pass


    @property
    def window(self):
        return self.window
    
    @window.setter
    def window(self, value):
        self.window = value    

    @property
    def player_list(self):
        return self.player_list
    
    @player_list.setter
    def player_list(self, value: list[Player]):
        self.player_list = value    
