"""The blitz version of our GameModel. This version updates the relevant GameModel
methods to include a Timer for each player.
Refer to GameModel and Timer documentation for more informations."""
from agon_project.model.game_model import GameModel
from agon_project.model.color import Color
from agon_project.model.timer import Timer
from agon_project.model.moves.position import Position
from agon_project.model.board import Board

from agon_project.constants import ( WHITE_QUEEN, BLACK_QUEEN,
                                    WHITE_GUARDS, BLACK_GUARDS)

SECONDS = 60

class GameModelBlitz(GameModel):
    """
    This class inherits the default model, adds a clock in its attribute.
    Instanciate this model in the main in order to run a blitz game.

    Version notes, 2nd March :
        - Saving a blitz game does not save the time taken to make a move 
        - Undo and redo doesn't affect the timer, look to disable this in the blitz game ?
    """
    def __init__(self, board, time_in_seconds : int = 600,
                 current_player=Color.WHITE, move_history = None ):
        super().__init__(board, current_player, move_history)
        if current_player == Color.WHITE :
            timer_cur_player = 'white'
        else :
            timer_cur_player = 'black'
        self.timer = Timer(time_in_seconds, timer_cur_player)
        self.display_time()
        self.start_countdown()

    def start_countdown(self):
        """
        When called, initialise the last_action_called attribute of the clock
        """
        self.timer.start_timer()

    def change_player(self):
        """
        Override : calls the parent class's method, but also changes the clock's current turn,
        as in pause the current player's clock and switch to decrement to opponent's clock
        """
        super().change_player()
        self.timer.switch_turn()
        self.display_time()

    def is_game_over(self) -> bool:
        """
        Override : also takes into consideration the remaining time of each player
        If the clock hits 0, the game is already over
        """
        return super().is_game_over() or self.timer.is_game_over()

    def get_winner(self) -> list[str]:
        """
        The winner for blitz is the person who reached the board winning condition first
        or the person who still has time while the other has ran out.
        """
        # Check if there is still time on the clock
        if self.timer.is_game_over() is False:
            # Call the parent implementation
            return super().get_winner()
        # No more time on the clock, the winner is determined from timout conditions
        else :
            # Delegate to the timer to determine the winner
            return self.timer.get_winner()

    def restart_game(self):
        """
        Override : restarting the game also restarts both the players clock
        """
        # Resets the board
        super().restart_game()
        # Resets the clock
        self.timer.restart()

    def display_time(self):
        """
        Displays the remaining time for both players in minutes and seconds.
        """
        white_minutes, white_seconds = divmod(self.timer.time_remaining['white'], 60)
        white_seconds = round(white_seconds, 1)
        black_minutes, black_seconds = divmod(self.timer.time_remaining['black'], 60)
        black_seconds = round(black_seconds, 1)
        print(f"White: {white_minutes}m {white_seconds}s "
              + f"| Black: {black_minutes}m {black_seconds}s")


    @staticmethod
    def make_model(time_limit_seconds : int = 600) -> 'GameModelBlitz':
        """Creates the blitz setup for agon"""
        list_white_guards = []
        list_black_guards = []
        for i in WHITE_GUARDS:
            list_white_guards.append(Position.from_int(i))
        for i in BLACK_GUARDS:
            list_black_guards.append(Position.from_int(i))
        board = Board(Position.from_int(WHITE_QUEEN), Position.from_int(BLACK_QUEEN),
                      list_white_guards, list_black_guards)
        model = GameModelBlitz(board, time_limit_seconds)
        return model
