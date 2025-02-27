from agon_project.model.game_model import GameModel
from agon_project.vue.game_view import GameView

class GameController:
    def __init__(self, model: GameModel, view: GameView):
        self.game_model = model
        self.game_view = view
    
    def start_game(self):
        while not self.game_model.is_game_over():
            self.game_view.display_board(self.game_model.get_board())
            move_str= self.game_view.get_user_move()
            move = self.game_model.convert_move(move_str)
            if self.game_model.validate_move(move):
                self.game_model.apply_move(move)
            else:
                self.game_view.display_message("Invalid move. Please try again.")
        self.game_view.display_board(self.game_model.get_board())
        self.game_view.display_message("Game over!")

