import pytest
from unittest.mock import Mock, patch, mock_open
import os
from io import StringIO
from agon_project.controller.game_controller import GameController
from agon_project.model.game_model import GameModel
from agon_project.model.moves.move import Move
from agon_project.vue.view_cli import view_cli
from agon_project.vue.view_gui import HexagonGrid


class TestGameController:
    def setup_method(self):
        """Initialize a GameController with mocked model and view before each test."""
        self.model = Mock(spec=GameModel)
        self.view = Mock(spec=view_cli)
        self.view.__class__.__name__ = "AgonCLI"
        self.view.win = Mock()
        self.controller = GameController(self.model, self.view)

    def test_handle_move_invalid(self):
        """Verify that an invalid move does not trigger the apply method and displays an error."""
        move_str = "f1 f2"
        self.model.convert_move.return_value = Mock(spec=Move)
        self.model.validate_move.return_value = False
        self.model.get_move_history.return_value = []
        self.model.get_current_player.return_value = "X"
        self.model.is_game_over.return_value = False
        self.controller.handle_move(move_str)
        self.model.apply_move.assert_not_called()
        self.view.update_game_state.assert_any_call("Invalid move. Please try again.")

    def test_handle_move_valid(self):
        """Ensure a valid move is processed and updates are reflected in the view."""
        move_str = "f1 f2"
        self.model.convert_move.return_value = Mock(spec=Move)
        self.model.validate_move.return_value = True
        self.model.get_move_history.return_value = ["O f1-f2"]
        self.model.get_current_player.return_value = "X"
        self.model.is_game_over.return_value = False
        self.controller.handle_move(move_str)
        self.model.apply_move.assert_called_once()
        self.view.display_board.assert_called_once()
        self.view.update_game_state.assert_called()

    def test_display_hint(self):
        """Check if the hint message from the model is shown by the view."""
        self.model.get_hint.return_value = "Try moving f1 to f2"
        self.controller.display_hint()
        self.view.update_game_state.assert_called_with("Hint: Try moving f1 to f2")

    def test_restart_game(self):
        """Test if restarting the game resets the model and updates the board in the view."""
        self.model.get_current_player.return_value = "O"
        self.controller.restart_game()
        self.model.restart_game.assert_called_once()
        self.view.display_board.assert_called_once()
        self.view.update_game_state.assert_called_once()

    def test_undo_move_with_history(self):
        """Verify undo functionality when at least one move exists in history."""
        self.model.move_history = ["move1"]
        self.model.get_current_player.return_value = "X"
        self.controller.undo_move()
        self.model.undo.assert_called_once()
        self.view.display_current_player.assert_called_once()
        self.view.display_board.assert_called_once()

    def test_undo_move_empty(self):
        """Ensure undo does not proceed when history is empty and message is shown."""
        self.model.move_history = []
        self.controller.undo_move()
        self.model.undo.assert_not_called()
        self.view.update_game_state.assert_called_with("No moves to undo.")
        self.view.display_board.assert_not_called()

    def test_redo_move_with_stack(self):
        """Test redo behavior when moves are available in the redo stack."""
        self.model.redo_stack = ["move1"]
        self.model.get_current_player.return_value = "O"
        self.controller.redo_move()
        self.model.redo.assert_called_once()
        self.view.display_current_player.assert_called_once()
        self.view.display_board.assert_called_once()

    def test_redo_move_empty(self):
        """Check that redo does nothing and shows message when redo stack is empty."""
        self.model.redo_stack = []
        self.controller.redo_move()
        self.model.redo.assert_not_called()
        self.view.update_game_state.assert_called_with("No moves to redo.")
        self.view.display_board.assert_not_called()

    @patch("builtins.exit")
    @patch("agon_project.vue.view_cli.AgonCLI.get_confirmation", return_value=False)
    def test_quit_game_cli_no_save(self, mock_exit, mock_input):
        """Verify CLI quit without saving when user declines save prompt."""
        self.controller.game_view = view_cli()
        with patch("agon_project.controller.game_controller.sys.exit") as mock_exit:
            self.controller.quit_game()
            self.view.display_message.assert_not_called()
            mock_exit.assert_called_once()

    @patch("builtins.input", return_value="y")
    @patch("builtins.exit")
    def test_quit_game_cli_save(self, mock_exit, mock_input):
        """Verify CLI quit with saving when user accepts save prompt."""
        with patch("agon_project.controller.game_controller.sys.exit") as mock_exit:
            self.controller.save_game = Mock()
            self.controller.quit_game()
            self.controller.save_game.assert_called_once()
            mock_exit.assert_called_once()

    @patch("builtins.exit")
    def test_quit_game_gui(self, mock_exit):
        """Check quit behavior in GUI mode where save is automatic."""
        self.controller.game_view = Mock(HexagonGrid)
        with patch("agon_project.controller.game_controller.sys.exit") as mock_exit:
            self.controller.save_game = Mock()
            self.controller.quit_game()
            self.controller.save_game.assert_called_once()
            mock_exit.assert_called_once()

    def test_save_game_gui_cancel(self):
        """Test save cancellation flow in GUI when no filename is returned."""
        self.controller.game_view = HexagonGrid(None)
        self.view.win.get_file_name.return_value = None
        self.model.get_move_history.return_value = []
        with patch("builtins.print") as mock_print:
            with patch("agon_project.vue.view_gui.HexagonGrid.get_file_name", return_value=""):
                self.controller.save_game()
        mock_print.assert_called_with("No file name provided. Save operation cancelled.")

    def test_load_game_gui_success(self):
        """Confirm loading of a game file in GUI mode and view refresh."""
        self.view.win.get_file_path.return_value = "test.txt"
        new_model = Mock()
        self.model.get_move_history.return_value = []
        with patch("agon_project.model.game_model.GameModel.load_game_from_file", return_value=new_model):
            self.controller.load_game()
        assert self.controller.game_model == new_model
        self.view.display_board.assert_called_once()
        self.view.display_message.assert_called_once()

    def test_load_game_gui_cancel(self):
        """Check that no action is taken when game load is canceled in GUI."""
        self.view.win.get_file_path.return_value = None
        with patch("builtins.print") as mock_print:
            self.controller.load_game()
        mock_print.assert_called_with("Aucun fichier sélectionné. Chargement annulé.")
        self.view.display_message.assert_not_called()

    def test_load_game_gui_error(self):
        """Ensure proper error handling during game load failure."""
        self.view.win.get_file_path.return_value = "game.txt"
        with patch("agon_project.model.game_model.GameModel.load_game_from_file", side_effect=OSError("error")):
            self.controller.load_game()
        self.view.display_message.assert_called_with("Failed to load game: error")

    def test_handle_command_valid(self):
        """Check that each valid command triggers the correct controller method."""
        self.controller.save_game = Mock()
        self.controller.quit_game = Mock()
        self.controller.undo_move = Mock()
        self.controller.redo_move = Mock()
        self.controller.restart_game = Mock()
        self.controller.handle_command("-s")
        self.controller.handle_command("-q")
        self.controller.handle_command("-u")
        self.controller.handle_command("-r")
        self.controller.handle_command("-rs")
        self.controller.save_game.assert_called_once()
        self.controller.quit_game.assert_called_once()
        self.controller.undo_move.assert_called_once()
        self.controller.redo_move.assert_called_once()
        self.controller.restart_game.assert_called_once()

    @patch("builtins.print")
    def test_handle_command_invalid(self, mock_print):
        """Display an error message when an unknown command is entered."""
        self.controller.handle_command("-z")
        mock_print.assert_called_with("Unknown command: -z")

    def test_load_game(self):
        """Ensure the game model is correctly updated after loading a saved file in GUI mode."""
        self.controller.name_view = "HexagonGrid"
        self.view.win.get_file_path.return_value = "test_save.txt"
        fake_model = Mock(spec=GameModel)
        with patch("agon_project.model.game_model.GameModel.load_game_from_file", return_value=fake_model) as mock_loader:
            self.controller.load_game()
        mock_loader.assert_called_once_with("test_save.txt")
        assert self.controller.game_model == fake_model
        self.view.display_board.assert_called_once()
        self.view.display_message.assert_called_once()

    def test_save_game_cli_with_filename(self):
        """Test saving game in CLI with a new filename and check that file is created and written."""
        self.controller.game_view = view_cli()
        self.model.get_board.return_value = "board_ascii"
        self.model.get_current_player = Mock(return_value="X")
        self.model.get_move_history.return_value = ["O f1-f2", "X e1-e2"]
        with patch("agon_project.vue.view_cli.AgonCLI.get_file_name", return_value="test_save"):
            with patch("os.makedirs") as mock_makedirs:
                with patch("builtins.open", create=True) as mock_open:
                    mock_file = StringIO()
                    mock_open.return_value.__enter__.return_value = mock_file
                    self.controller.save_game()
                    mock_makedirs.assert_called_once()
                    mock_open.assert_called_once()
                    args, kwargs = mock_open.call_args
                    assert "test_save.txt" in args[0]
                    assert args[1] == "w"

    def test_save_game_cli_overwrite_yes(self):
        """Test that a file is overwritten in CLI when the user confirms overwrite."""
        self.controller.game_view = view_cli()
        self.model.get_board.return_value = "board_ascii"
        self.model.get_current_player = Mock(return_value="O")
        self.model.get_move_history.return_value = ["O f1-f2"]
        with patch("agon_project.vue.view_cli.AgonCLI.get_file_name", return_value="existing_file"):
            with patch("agon_project.vue.view_cli.AgonCLI.get_confirmation", return_value=True):
                with patch("os.makedirs"):
                    with patch("os.path.exists", return_value=True):
                        with patch("builtins.open", create=True) as mock_open:
                            mock_file = StringIO()
                            mock_open.return_value.__enter__.return_value = mock_file
                            with patch("builtins.print") as mock_print:
                                self.controller.save_game()
                                mock_open.assert_called_once()
                                mock_print.assert_called_with("Game saved to ./agon_project/saves/existing_file.txt")

    def test_save_game_cli_overwrite_no(self):
        """Ensure save is aborted when user denies overwrite confirmation in CLI."""
        self.controller.game_view = view_cli()
        self.model.get_board.return_value = "board_ascii"
        self.model.get_current_player = Mock(return_value="O")
        self.model.get_move_history.return_value = ["O f1-f2"]
        with patch("agon_project.vue.view_cli.AgonCLI.get_file_name", return_value="existing_file"):
            with patch("agon_project.vue.view_cli.AgonCLI.get_confirmation", return_value=False):
                with patch("os.makedirs"):
                    with patch("os.path.exists", return_value=True):
                        with patch("builtins.open", create=True) as mock_open:
                            with patch("builtins.print") as mock_print:
                                self.controller.save_game()
                                mock_open.assert_not_called()
                                mock_print.assert_called_with("Save operation cancelled.")
