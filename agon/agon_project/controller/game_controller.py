""""""
import os
from datetime import datetime
from agon_project.model.game_model import GameModel
from agon_project.vue.view_cli import AgonCLI
SECONDS = 60

class GameController:
    """
    The controller of our MVC architecture
    """
    def __init__(self, model: GameModel, view: AgonCLI):
        """
        To create the controller, we can give it either the default GameModel object of GameModelBlitz object
        double check if we can give a guiview ? 
        """
        self.game_model = model
        self.game_view = view
        self.name_view = self.game_view.__class__.__name__
        self.move_str = None

    def start_game(self) -> None:
        """
        The game loop for our CLI version
        """
        self.game_view.display_message("White (O) starts the game")
        self.game_view.display_board(self.game_model.get_board())
        self.game_view.display_history(self.game_model.get_move_history())
        while not self.game_model.is_game_over():
            while self.move_str is None:
                self.move_str = self.game_view.get_user_move()
                #handling commands here
                if self.move_str.startswith('-'):
                    self.handle_command(self.move_str)
                    self.move_str = None
            self.handle_move()
        winner = self.game_model.get_winner()
        self.game_view.display_end_game_msg(winner[0] + " by " + winner[1])

    def handle_move(self) -> None:
        """
        Receives the move from the view, checks if it is a legal move, then applies to the model
        Requires a syntaxically correct move from the view
        Checks for legality of the move, depending on the state of the board
        If move is illegal, calls the view to display invalid move message
        """
        board_state = ""
        if self.name_view == "HexagonGrid":
            self.move_str = self.game_view.get_user_move()
        move = self.game_model.convert_move(self.move_str)
        if self.game_model.validate_move(move):
            self.game_model.apply_move(move)
            if hasattr(self.game_view, 'win') and hasattr(self.game_view.win, 'game_state_label'):
                self.game_view.win.game_state_label.set_text("In progress")
            self.game_view.display_message(self.display_current_player())
        else:
            self.game_view.display_message("Invalid move. Please try again.")
        move_history = self.game_model.get_move_history()
        if move_history:
            board_state = str(len(move_history)) + ". " + move_history[len(move_history)-1]
        self.move_str = None
        self.game_view.display_board(self.game_model.get_board())
        self.game_view.display_history(self.game_model.get_move_history())
        if self.name_view == "HexagonGrid":
            if self.game_model.is_game_over():
                winner = self.game_model.get_winner()
                self.game_view.display_message("GAME OVER ! Winner is "+ winner[0] + " by " + winner[1])

    def handle_command(self, command: str) -> None:
        """
        This method calls the appropriate method to handle the given command
        We cannot chain commands yet, only one single command per input

        If the command is invalid (only in the case of CLI view) display an error message to stdout
        """
        special_commands = {
            "-s": self.save_game,
            "-q": self.quit_game,
            "-u": self.undo_move,
            "-r": self.redo_move,
            "-rs": self.restart_game,
            # Add more commands here
        }
        # Execute the command if it exists
        if command in special_commands:
            special_commands[command]()
        else:
            print(f"Unknown command: {command}")

    def save_game(self, folder_path="./agon_project/saves"):
        """
        Creates a file that can be restored to save a game
        The first line is the current player ('O' for white, 'X' for black)
        The second is the board's ascii representation
        
        Files are saved in 'agon/agon_project/saves'
        """

        # Ensure the folder exists
        os.makedirs(folder_path, exist_ok=True)

        # Get the ASCII representation of the board from the model
        board = self.game_model.get_board()
        current_player = self.get_current_player()
        history = self.game_model.get_move_history()
        history_str = "\n".join(history)

        # Generate the file name from the current date and time

        if self.name_view == "AgonCLI":
            file_name = input("Enter the name of the file: ")
            if not file_name:
                file_name = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        else :
            file_name = self.game_view.win.get_file_name(default=datetime.now().strftime("%Y-%m-%d_%H-%M-%S"))
            if not file_name:
                print("No file name provided. Save operation cancelled.")
                return
              
        file_path = os.path.join(folder_path, file_name + ".txt")
        if os.path.exists(file_path):
            if self.name_view == "AgonCLI":
                overwrite = input(f"The file '{file_name}.txt' already exists. Do you want to overwrite it? (Y/n): ")
                if overwrite.lower() not in ["y", "yes", ""]:
                    print("Save operation cancelled.")
                    return
            else:  # GUI
                overwrite = self.game_view.win.confirm_overwrite(file_name)
                if not overwrite:
                    print("Save operation cancelled.")
                    return

        with open(file_path, "w") as file:
            file.write(current_player + "\n")
            file.write(board + "\n")
            file.write(history_str)

        print(f"Game saved to {file_path}")

    def load_game(self, file_path=None):
        """
        Loads a saved game from a file and updates the model and view accordingly.
        """
        file_path = self.game_view.win.get_file_path()
        if not file_path:
            print("Aucun fichier sélectionné. Chargement annulé.")
            return

        try:
            new_model = GameModel.load_game_from_file(file_path)
            self.game_model = new_model

            self.game_view.display_board(self.game_model.get_board())
            self.save_path = file_path
            self.game_view.display_message("Game successfully loaded"+self.display_current_player())
        except Exception as e:
            self.game_view.display_message(f"Failed to load game: {e}")

    def quit_game(self):
        """
        Exits the game, but checks if user wants to save first
        """
        if self.name_view == "HexagonGrid":
            self.save_game()
        else:
            answer = input("Do you want to save the game? Y/n\n")
            if answer in ["", "Y", "y"]:
                self.save_game()
        print("Game quit")
        exit()

    def display_hint(self):
        """
        Displays a notification message with the current player's hint.
        Not implemeted yet because no heuristic 
        """
        hint = self.game_model.get_hint()
        self.game_view.display_message(f"Hint: {hint}")

    def undo_move(self):
        """
        Undoes the last move using the model's undo method.
        Displays the updated board or an error message if no move can be undone.
        """
        if len(self.game_model.move_history) == 0:
            self.game_view.win.game_state_label.set_text("No moves to undo.")
        else:
            self.game_model.undo()
            self.game_view.display_board(self.game_model.get_board())
            if hasattr(self.game_view, 'win') and hasattr(self.game_view.win, 'game_state_label'):
                self.game_view.win.game_state_label.set_text("Move undone.")
            self.game_view.display_message(self.display_current_player())
            self.game_view.display_history(self.game_model.get_move_history())

    def redo_move(self):
        """
        Redoes the last undone move using the model's redo method.
        Displays the updated board or an error message if no move can be redone.
        """
        if len(self.game_model.redo_stack) == 0:
            self.game_view.win.game_state_label.set_text("No moves to redo.")
        else:
            self.game_model.redo()
            self.game_view.display_board(self.game_model.get_board())
            if hasattr(self.game_view, 'win') and hasattr(self.game_view.win, 'game_state_label'):
                self.game_view.win.game_state_label.set_text("Move redone.")
            self.game_view.display_message(self.display_current_player())
            self.game_view.display_history(self.game_model.get_move_history())

    def restart_game(self):
        """
        Calls the game model's restart to set the game state back to initial state
        Ensures that it is compatible with both versions of the game model (blitz & vanilla)
        """
        self.game_model.restart_game()
        self.game_view.display_board(self.game_model.get_board())
        self.game_view.display_history(self.game_model.get_move_history())
        self.game_view.win.game_state_label.set_text("Game restarted.")
    
    def get_current_player(self):
        """"""
        return self.game_model.get_current_player()
    
    def display_current_player(self):
        """
        Delegates work to the view to display the current player
        """
        if self.name_view == "HexagonGrid":
            match self.get_current_player():
                case "X":
                    Player = "BLACK"
                case "O":
                    Player = "WHITE"
        else:
            Player = self.get_current_player()
        return "\n"+Player+" Player Turn"
