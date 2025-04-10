"""A test case to check the agon_project.vue.view_cli module"""
import pytest
from io import StringIO
from agon_project.vue.view_cli import ViewCLI
from unittest.mock import patch

class TestValidateMove():       
    """Test cases for the validate_move method of ViewCLI."""
    def test_validate_move(self):
        """Test basic valid and invalid move formats."""
        view = ViewCLI(6)
        assert view.validate_move("a1 a2") is True
        assert view.validate_move("k11 k10") is True
        assert view.validate_move("a a") is False
        assert view.validate_move("ab ac") is False
        assert view.validate_move("") is False

    def test_validate_move_invalid_format(self):
        """Test various invalid move formats."""
        view = ViewCLI(6)
        assert view.validate_move("") is False
        assert view.validate_move("a1") is False
        assert view.validate_move("a1 a2 a3") is False

    def test_validate_move_case_insensitive(self):
        """Test case insensitivity and special character handling."""
        view = ViewCLI(6)
        assert view.validate_move("A1 A2") is True
        assert view.validate_move("K11 K10") is True
        assert view.validate_move("A A") is False
        assert view.validate_move("A1 a2") is True        
        assert view.validate_move("a a") is False
        assert view.validate_move("a1a2") is False
        assert view.validate_move("a1-a2") is False
        assert view.validate_move("a1,a2") is False

    def test_validate_move_out_of_bounds(self):
        """Test moves that are outside the board boundaries."""
        view = ViewCLI(6)
        assert view.validate_move("z1 z2") is False
        assert view.validate_move("a0 a1") is False
        assert view.validate_move("a1 a12") is False

    def test_validate_move_same_position(self):
        """Test moves where source and destination are the same."""
        view = ViewCLI(6)
        assert view.validate_move("a1 a1") is False
        assert view.validate_move("k10 k10") is False


class TestGetUserMove:
    """Test cases for the get_user_move method of ViewCLI."""

    @patch("builtins.input", side_effect=["a2 b3"])
    def test_get_user_move_valid(self, mock_input):
        """Test valid user input."""
        view = ViewCLI(6)
        assert view.get_user_move() == "a2 b3"

    @patch("builtins.input", side_effect=["a2 a2", "b1 c2"])
    def test_get_user_move_invalid_then_valid(self, mock_input):
        """Test invalid input followed by valid input."""
        view = ViewCLI(6)
        assert view.get_user_move() == "b1 c2"

    @patch("builtins.input", side_effect=["a0 b1", "a1 b2"])
    def test_get_user_move_out_of_bounds_then_valid(self, mock_input):
        """Test out-of-bounds input followed by valid input."""
        view = ViewCLI(6)
        assert view.get_user_move() == "a1 b2"

    @patch("builtins.input", side_effect=["-s"])
    def test_get_user_command_valid(self, mock_input):
        """Test valid command input."""
        view = ViewCLI(6)
        assert view.get_user_move() == "-s"

    @patch("builtins.input", side_effect=["-z", "-q"])
    def test_get_user_command_invalid_then_valid(self, mock_input):
        """Test invalid command followed by valid command."""
        view = ViewCLI(6)
        assert view.get_user_move() == "-q"

    @patch("builtins.input", side_effect=["z9 y10", "b1 b2"])
    def test_get_user_move_completely_invalid_then_valid(self, mock_input):
        """Test completely invalid input followed by valid input."""
        view = ViewCLI(6)
        assert view.get_user_move() == "b1 b2"


class TestValidateCommand:
    """Test cases for command validation in ViewCLI."""

    def test_validate_command(self):
        """Test valid and invalid commands."""
        view = ViewCLI(6)
        assert view.validate_command("-s") is True
        assert view.validate_command("-q") is True
        assert view.validate_command("-u") is True
        assert view.validate_command("-r") is True
        assert view.validate_command("-x") is False
        assert view.validate_command("start") is False
        assert view.validate_command("s") is False

    def test_validate_command_case(self):
        """Test case sensitivity in command validation."""
        view = ViewCLI(6)
        assert view.validate_command("-S") is False
        assert view.validate_command("-Q") is False
        assert view.validate_command("-U") is False
        assert view.validate_command("-R") is False
        assert view.validate_command("-s") is True

class TestBoardSize:
    """Test cases for board size handling in ViewCLI."""

    def test_board_size(self):
        """Test correct board size initialization."""
        view = ViewCLI(6)
        expected_size = 6
        expected_lenght = 11
        assert (view.get_board_size() == expected_size)
        assert (view.get_board_length() == expected_lenght)

    def test_board_size_invalid_type(self):
        """Test invalid type for board size initialization."""
        with pytest.raises(TypeError):
            ViewCLI("6")

    def test_board_size_invalid_negative(self):
        """Test negative value for board size initialization."""
        with pytest.raises(ValueError):
            ViewCLI(-6)



class TestDisplayMethods:
    """Test cases for display methods in ViewCLI."""

    def test_display_message(self, capsys):
        """Test message display functionality."""
        view = ViewCLI(6)
        view.display_message("Test message")
        captured = capsys.readouterr()
        assert "Test message" in captured.out

    def test_display_end_game_msg(self, capsys):
        """Test end game message display."""
        view = ViewCLI(6)
        view.display_end_game_msg("Player 1")
        captured = capsys.readouterr()
        assert "Game over! The winner is Player 1" in captured.out


class TestDisplayBoard:
    """Test cases for board display functionality in ViewCLI."""

    def test_display_board_output(self, capsys):
        """Test the output format of board display."""
        view = ViewCLI()
        default_board = "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
        view.display_board(default_board)
        
        captured = capsys.readouterr()
        output = captured.out
        
        expected_output="""\
     K /_ X _ _ O _\\
    J /O _ _ _ _ _ X\\
   I /_ _ _ _ _ _ _ _\\
  H /X _ _ _ _ _ _ _ O\\
 G /_ _ _ _ _ _ _ _ _ _\\
F |Q _ _ _ _ + _ _ _ _ q|
 E \\_ _ _ _ _ _ _ _ _ _/ 11
  D \\X _ _ _ _ _ _ _ O/ 10
   C \\_ _ _ _ _ _ _ _/ 9
    B \\O _ _ _ _ _ X/ 8
     A \\_ X _ _ O _/ 7
        1 2 3 4 5 6"""

        assert expected_output in output, f"\nEXPECTED:\n{expected_output}\n\nGOT:\n{output}"


    def test_display_board_wrong_size(self, capsys):
        """Tests the display of a 5x5 board (incorrect size)"""
        view = ViewCLI()
        board_str = "X_O _OX XO_ OX_ _XO"
        
        with pytest.raises(ValueError):
            view.display_board(board_str)
        
    def test_display_board_wrong_format(self, capsys):
        """Tests the display of a board with an incorrect format"""
        view = ViewCLI()
        board_str = 8479024190065454401283953068495252019693111260438709729363386291395227481358247528106717056009411546564405852725179172031      
        with pytest.raises(TypeError):
            view.display_board(board_str)
        

    def test_display_board_empty(self, capsys):
        """Tests the display of an empty board"""
        view = ViewCLI()
        board_str = "X"
 
        with pytest.raises(ValueError):
            view.display_board(board_str)
