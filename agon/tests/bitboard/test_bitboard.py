"""A test case to check the agon_project.model.board module"""

import pytest

from agon_project.model.board.Bitboard import *

def test_constructor():
    """Test the hello function"""
    x = Bitboard()
    assert x.bits == 0


class TestBitboardSetBit:
    """Test class for the set_bit method of the Bitboard class.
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


class TestBitboardGetBit:

    # Tests positifs
    def test_get_bit(self):
        x = Bitboard(256)
        assert x.get_bit(8) == 1

    def test_get_bit_on_values(self):
        x = Bitboard(pow(2, 127)-1)
        for i in range(MIN, MAX):
            assert x.get_bit(i) == 1

    def test_get_bit_off_values(self):
        x = Bitboard()
        for i in range(MIN, MAX):
            assert x.get_bit(i) == 0

    # Tests négatifs
    def test_get_bit_invalid_negative(self):
        with pytest.raises(ValueError):
            x = Bitboard(6452)
            x.get_bit(-5)

    def test_get_bit_invalid_positive(self):
        with pytest.raises(ValueError):
            x = Bitboard(6452)
            x.get_bit(MAX + 1)

    def test_get_bit_invalid_number(self):
        with pytest.raises(TypeError):
            x = Bitboard(1)
            x.get_bit(0.5)


class TestBitboardClearBit:
    """Test class for the clear_bit method of the Bitboard class
    This method valid function domain is [[0, 126]]
    """
    # Tests positifs
    def test_clear_bit(self):
        """Tests if clearing a bit yields the expected result"""
        x = Bitboard(256)
        x.clear_bit(8)
        assert x.bits == 0

    def test_clear_bit_already_clear(self):
        """Tests if clearing a bit already on yields the expected result"""
        x = Bitboard(2)
        x.clear_bit(3)
        assert x.bits == 2

    def test_clear_bit_max_valid(self):
        """Tests if clearing the maximum bit allowed by the function yields the expected result"""
        x = Bitboard(pow(2, 126))
        x.clear_bit(126)
        assert x.bits == 0

    def test_clear_bit_multiple_clears(self):
        """Tests if clearing multiple bits on the same bitboard yields the expected result"""
        x = Bitboard(pow(2, 115) + pow(2, 96) + pow(2, 27) + pow(2, 6))
        x.clear_bit(115)
        x.clear_bit(96)
        x.clear_bit(27)
        assert x.bits == pow(2, 6)


    # Tests négatifs
    def test_clear_bit_invalid_negative(self):
        """Tests if trying to clear a negative bit raises an exception"""
        with pytest.raises(ValueError):
            x = Bitboard(89)
            x.clear_bit(-5)

    def test_clear_bit_invalid_positive(self):
        """Tests if trying to clear a bit beyond the upper bound raises an exception"""
        with pytest.raises(ValueError):
            x = Bitboard(45)
            x.clear_bit(157)

    def test_clear_bit_invalid_number(self):
        """Tests if trying to clear a bit using a float instead of an integer raises an exception"""
        with pytest.raises(TypeError):
            x = Bitboard(5863)
            x.clear_bit(15.2)


class TestBitboardAndOp:
    """Test class for the and_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    
    def test_bitboard_and_op(self):
        b1 = Bitboard(pow(2, 127) - 1)
        b2 = Bitboard(158762)
        assert b1.and_op(b2).bits == b2.bits

    #Todo: more tests on valid and invalid cases


class TestBitboardOrOp:
    """Test class for the or_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    
    def test_bitboard_or_op(self):
        b1 = Bitboard(8756912)
        b2 = Bitboard(158762)
        assert b1.or_op(b2).bits == (8756912 | 158762)

    #Todo: more tests on valid and invalid cases


class TestBitboardXorOp:
    """Test class for the xor_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    
    def test_bitboard_xor_op(self):
        b1 = Bitboard(78999153)
        b2 = Bitboard(158762)
        assert b1.xor_op(b2).bits == (78999153 ^ 158762)

    #Todo: more tests on valid and invalid cases


class TestBitboardNotOp:
    pass


class TestBitboardLshiftOp:
    pass


class TestBitboardRshiftOp:
    pass
