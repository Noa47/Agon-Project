import pytest

from agon_project.model.Moves.Position import Position  # Replace 'your_module' with the actual module name

def test_position_initialization_from_1D():
    pos = Position(3)
    assert pos.row == 0
    assert pos.col == 3

    pos = Position(12)
    assert pos.row == 1
    assert pos.col == 1

def test_position_initialization_fail_1D():
    with pytest.raises(ValueError):
        Position(121)

def test_position_initialization_from_2D():
    pos = Position(2,3)
    assert pos.row == 2
    assert pos.col == 3

def test_position_initializatio_from_2D_fail():
    # we input a coordinate outside of bounds 
    with pytest.raises(ValueError):
        Position(14, 10)
    
    # correct inputs doesn't raise anything
    Position(1, 1)

def test_position_to_string():
    pos_string = Position(0,0).to_string()
    assert pos_string == "A0"
    pos_string = Position(10, 2).to_string()
    assert pos_string == "K2"

if __name__ == "__main__":
    pytest.main()