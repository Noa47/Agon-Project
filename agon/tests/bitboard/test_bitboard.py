"""A test case to check the agon_project.model.board module"""

import pytest

from agon.agon_project.model.board.Bitboard import *

def test_constructor():
    """Test the hello function"""
    x = Bitboard()
    assert x.bits == 0

# Fonction Bitboard.set_bit
# Domaine de validité de la fonction: [[0, 126]]
# VERIFIER SI C'EST 126 OU 127
class TestBitboardSetBit:
    """Test class for the set_bit method of the Bitboard class
    This method valid function domain is [[0, 126]]
    Todo: check if the upper bound is correct or supposed to be 127
    """
    # Tests positifs
    def test_set_bit(self):
        """Tests if setting a bit yields the expected result"""
        x = Bitboard()
        x.set_bit(8)
        assert x.bits == 256

    def test_set_bit_already_set(self):
        """Tests if setting a bit already on yields the expected result"""
        x = Bitboard(8)
        x.set_bit(3)
        assert x.bits == 8

    def test_set_bit_max_valid(self):
        """Tests if setting the maximum bit allowed by the function yields the expected result"""
        x = Bitboard()
        x.set_bit(126)
        assert x.bits == pow(2, 126)

    def test_set_bit_multiple_sets(self):
        """Tests if setting multiple bits on the same bitboard yields the expected result"""
        x = Bitboard()
        x.set_bit(107)
        x.set_bit(57)
        x.set_bit(3)
        x.set_bit(26)
        expected_result = pow(2, 107) + pow(2, 57) + pow(2, 3) + pow(2, 26)
        assert x.bits == expected_result


    # Tests négatifs
    def test_set_bit_invalid_negative(self):
        """Tests if trying to set a negative bit raises an exception"""
        with pytest.raises(ValueError):
            x = Bitboard()
            x.set_bit(-5)

    def test_set_bit_invalid_positive(self):
        """Tests if trying to set a bit beyond the upper bound raises an exception"""
        with pytest.raises(ValueError):
            x = Bitboard()
            x.set_bit(157)

    def test_set_bit_invalid_number(self):
        """Tests if trying to set a bit using a float instead of an integer raises an exception"""
        with pytest.raises(TypeError):
            x = Bitboard()
            x.set_bit(15.2)


def test_get_bit():
    x = Bitboard()
    assert(x.get_bit(4) == 0)
    x.set_bit(10)
    assert(x.get_bit(10)== 1)

def test_clear_bit():
    x = Bitboard()
    x.set_bit(10)
    assert(x.get_bit(10) == 1)
    x.clear_bit(10)
    assert(x.get_bit(10) == 0)
