from agon_project.model.game_model import GameModel
from agon_project.vue.view_cli import AgonCLI

class GameController:
    def __init__(self, model: GameModel, view: AgonCLI):
        self.game_model = model
        self.game_view = view
        self.name_view = self.game_view.__class__.__name__
        self.move_str = None

    def start_game(self):
        self.game_view.display_board(self.game_model.get_board())
        while not self.game_model.is_game_over():
            while self.move_str is None:
                self.move_str= self.game_view.get_user_move()
            self.handle_move()
        self.game_view.display_end_game_msg(self.game_model.get_winner())


    def handle_move(self):
        if self.name_view == "HexagonGrid":
            self.move_str = self.game_view.get_user_move()
        move = self.game_model.convert_move(self.move_str)
        if self.game_model.validate_move(move):
            self.game_model.apply_move(move)
            self.game_model.change_player()
        else:
            self.game_view.display_message("Invalid move. Please try again.")
        move_history = self.game_model.get_move_history()
        if move_history:
            self.game_view.display_message(str(len(move_history)) + ". " + 
                                        move_history[len(move_history)-1])
        self.move_str = None
        self.game_view.display_board(self.game_model.get_board())
