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
                self.move_str = self.game_view.get_user_move()
                if self.move_str.startswith('-'):
                    self.handle_command(self.move_str)
                    self.move_str = None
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

    def handle_command(self, command: str):
        special_commands = {
            "-s": self.save_game,
            "-q": self.quit_game,
            "-u": self.undo_move,
            "-r": self.restart_game,
            # Add more commands here
        }
        # Execute the command if it exists
        if command in special_commands:
            special_commands[command]()
        else:
            print(f"Unknown command: {command}")

    def save_game(self):
        print("Game saved")

    def quit_game(self):
        print("Game quit")
        exit()

    def undo_move(self):
        print("Move undone")

    def restart_game(self):
        print("Game restarted")
