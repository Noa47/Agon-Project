"""Test module for the classes responsible for representing data used
by our model (positions, piece color, etc...)
"""
#pylint: disable=no-self-use
import pytest
from agon_project.model.moves.position import Position
from agon_project.model.color import Color
from agon_project.model.game_status import GameStatus, EndgameCondition, Winner
from agon_project.constants import COLS

class TestPosition:
    """Test class for the position module"""
    def test_constructor(self):
        """Tests if using the position constructor with valid arguments
        does not throw an exception"""
        Position(0, 10)

    def test_constructor_invalid_negative_row(self):
        """Tests if using the position constructor with a negative
        row argument throws an exception"""
        with pytest.raises(ValueError):
            Position(-1, 8)

    def test_constructor_invalid_negative_col(self):
        """Tests if using the position constructor with a negative
        column argument throws an exception"""
        with pytest.raises(ValueError):
            Position(4, -7)

    def test_constructor_invalid_positive_row(self):
        """Tests if using the position constructor with a positive
        row argument out of the board bounds throws an exception"""
        with pytest.raises(ValueError):
            Position(15, 7)

    def test_constructor_invalid_positive_col(self):
        """Tests if using the position constructor with a positive
        row argument out of the board bounds throws an exception"""
        with pytest.raises(ValueError):
            Position(2, COLS)

    def test_get_row(self):
        """Tests if the method get_row returns the correct number"""
        assert Position(2, 8).get_row() == 2

    def test_get_col(self):
        """Tests if the method get_col returns the correct number"""
        assert Position(8, 8).get_col() == 8

    def test_from_int(self):
        """Tests if the constructor from_int creates the correct Position object"""
        pos = Position.from_int(78)
        assert pos.get_row() == 7
        assert pos.get_col() == 1

    def test_from_int_zero(self):
        """Tests if the constructor from_int works when passing 0"""
        pos = Position.from_int(0)
        assert pos.get_row() == 0
        assert pos.get_col() == 0

    def test_from_int_invalid_negative(self):
        """Tests if the constructor from_int throws an exception
        when passing an invalid negative number argument"""
        with pytest.raises(ValueError):
            Position.from_int(-68)
        with pytest.raises(ValueError):
            Position.from_int(-1)

    def test_from_int_invalid_positive(self):
        """Tests if the constructor from_int throws an exception
        when passing an invalid positive out of bound positive argument"""
        with pytest.raises(ValueError):
            Position.from_int(COLS*COLS)

    def test_to_int(self):
        """Tests if the method to_int returns the correct number"""
        assert Position(7, 1).to_int() == 78

    def test_to_int_zero(self):
        """Tests if the method to_int returns zero on a position
        with cols and rows equal to zero"""
        assert Position(0, 0).to_int() == 0

    def test_equal(self):
        """Tests if the equal operator returns true when used
        on two equal positions"""
        assert Position(5, 3) == Position(5, 3)

    def test_equal_from_int(self):
        """Tests if the equal operator returns true when used
        on a position created using the normal constructor and on one used using
        the from_int constructor"""
        assert Position(10, 7) == Position.from_int(117)

    def test_not_equal_different_types(self):
        """Tests if the equal operator returns false when used on
        a position and a different object"""
        assert Position(0, 6) != 6

    def test_not_equal_different_positions(self):
        """Tests if two different positions are not equal"""
        assert Position(7, 1) != Position(7, 2)

    def test_less_than(self):
        """Tests if the less than operation works on Positions"""
        assert Position(5, 10) < Position(7, 0)

    def test_invalid_less_than(self):
        """Tests if the less than operation throws an exception if used
        on a position and a different data type"""
        with pytest.raises(TypeError):
            assert Position(1, 1) < "a"

class TestColor:
    """Test class for the color module"""
    def test_white_opposite(self):
        """Tests if the opposite method returns the color BLACK when used
        on WHITE"""
        assert Color.WHITE.opposite() == Color.BLACK

    def test_black_opposite(self):
        """Tests if the opposite method returns the color WHITE when used
        on BLACK"""
        assert Color.BLACK.opposite() == Color.WHITE

    def test_white_string(self):
        """Tests if the string representation of the color WHITE is 'O'"""
        assert str(Color.WHITE) == 'O'

    def test_black_string(self):
        """Tests if the string representation of the color BLACK is 'X'"""
        assert str(Color.BLACK) == 'X'

class TestGameStatus:
    """Test class for the game_status module"""
    def test_equal_winner(self):
        """Tests if the equality operator of the Winner enum returns true
        on values that are equal"""
        assert Winner.DRAW == Winner.DRAW

    def test_not_equal_winner(self):
        """Tests if the equality operator of the Winner enum returns false
        on values that are not equal"""
        assert Winner.WHITE != Winner.NONE

    def test_not_equal_winner_other(self):
        """Tests if the equality operator of the Winner enum returns false
        when used on a winner and another data type"""
        assert Winner.WHITE != Winner.WHITE.value

    def test_equal_endgame_condition(self):
        """Tests if the equality operator of the EndgameCondition enum returns true
        on values that are equal"""
        assert EndgameCondition.CONTROLLED_THRONE == EndgameCondition.CONTROLLED_THRONE

    def test_not_equal_endgame_condition(self):
        """Tests if the equality operator of the EndgameCondition enum returns false
        on values that are not equal"""
        assert EndgameCondition.GAME_STILL_IN_PROGRESS != EndgameCondition.SURROUNDED_EMPTY_THRONE

    def test_not_equal_endgame_condition_other(self):
        """Tests if the equality operator of the EndgameCondition enum returns false
        when used on an EndgameCondition and another data type"""
        assert EndgameCondition.TIMEOUT != 8

    def test_game_status_constructor(self):
        """Tests if the constructor of the GameStatus class works correctly with valid
        arguments"""
        assert GameStatus(Winner.BLACK, EndgameCondition.CONTROLLED_THRONE)

    def test_game_status_constructor_invalid_no_winner(self):
        """Tests if the constructor of the GameStatus class raises an error when given
        incoherent arguments when either indicates the game is still in progress"""
        with pytest.raises(ValueError):
            GameStatus(Winner.NONE, EndgameCondition.TIMEOUT)
        with pytest.raises(ValueError):
            GameStatus(Winner.WHITE, EndgameCondition.GAME_STILL_IN_PROGRESS)

    def test_game_status_constructor_invalid_draw(self):
        """Tests if the constructor of the GameStatus class raises an error when given
        incoherent arguments when either indicates the game is drawn"""
        with pytest.raises(ValueError):
            GameStatus(Winner.WHITE, EndgameCondition.DRAWING_POSITION)
        with pytest.raises(ValueError):
            GameStatus(Winner.DRAW, EndgameCondition.SURROUNDED_EMPTY_THRONE)

    def test_game_status_get_winner(self):
        """Tests if the method get_winner of the GameStatus class returns the correct
        value"""
        assert GameStatus(Winner.WHITE, EndgameCondition.TIMEOUT).get_winner() == Winner.WHITE

    def test_game_status_get_endgame_condition(self):
        """Tests if the method get_winner of the GameStatus class returns the correct
        value"""
        game_status = GameStatus(Winner.WHITE, EndgameCondition.TIMEOUT)
        assert game_status.get_endgame_condition() == EndgameCondition.TIMEOUT

    def test_game_status_is_over(self):
        """Tests if the method is_over of the GameStatus class returns true on
        a status of a finished game"""
        game_status = GameStatus(Winner.BLACK, EndgameCondition.CONTROLLED_THRONE)
        assert game_status.is_over()

    def test_game_status_is_over_draw(self):
        """Tests if the method is_over of the GameStatus class returns true on
        a status of a drawn game"""
        game_status = GameStatus(Winner.DRAW, EndgameCondition.DRAWING_POSITION)
        assert game_status.is_over()

    def test_game_stats_is_over_false(self):
        """Tests if the method is_over of the GameStatus class returns false on
        a status of a game still in progress"""
        game_status = GameStatus(Winner.NONE, EndgameCondition.GAME_STILL_IN_PROGRESS)
        assert not game_status.is_over()

    def test_equal_game_status(self):
        """Tests if the equality operator of the GameStatus class returns true
        on values that are equal"""
        game_status_1 = GameStatus(Winner.NONE, EndgameCondition.GAME_STILL_IN_PROGRESS)
        game_status_2 = GameStatus(Winner.NONE, EndgameCondition.GAME_STILL_IN_PROGRESS)
        assert game_status_1 == game_status_2

    def test_not_equal_game_status(self):
        """Tests if the equality operator of the GameStatus class returns false
        on values that are not equal"""
        game_status_1 = GameStatus(Winner.NONE, EndgameCondition.GAME_STILL_IN_PROGRESS)
        game_status_2 = GameStatus(Winner.WHITE, EndgameCondition.FORFEIT)
        assert game_status_1 != game_status_2

    def test_not_equal_game_status_other(self):
        """Tests if the equality operator of the GameStatus class returns false
        when used on a GameStatus and another data type"""
        game_status_1 = GameStatus(Winner.NONE, EndgameCondition.GAME_STILL_IN_PROGRESS)
        assert game_status_1 != Winner.NONE
