"""A test case to check the agon_project.model.board module"""

import pytest

from agon_project.model.board.Bitboard import *

class TestBitboardConstructor:
    # Tests positifs
    def test_constructor(self):
        x = Bitboard(78302)
        assert x.bits == 78302

    def test_constructor_empty(self):
        x = Bitboard()
        assert x.bits == 0

    def test_constructor_max_number(self):
        x = Bitboard(pow(2, MAX))
        assert x.bits == pow(2, MAX)

    # Tests négatifs
    def test_constructor_invalid_negative(self):
        with pytest.raises(Exception):
            Bitboard(-1)

    def test_constructor_invalid_positive(self):
        with pytest.raises(Exception):
            Bitboard(pow(2, MAX) + 1)

    def test_constructor_invalid_number(self):
        with pytest.raises(Exception):
            Bitboard(85.6)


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


class TestBitboardSetBitsFromList:
    # Tests positifs
    def test_set_bits_from_list(self):
        """Tests if setting a bit yields the expected result"""
        x = Bitboard()
        x.set_bits_from_list([8])
        assert x.bits == 256

    def test_set_bits_from_list_already_set(self):
        """Tests if setting a bit already on yields the expected result"""
        x = Bitboard(8)
        x.set_bits_from_list([3])
        assert x.bits == 8

    def test_set_bits_from_list_max_valid(self):
        """Tests if setting the maximum bit allowed by the function yields the expected result"""
        x = Bitboard()
        x.set_bits_from_list([126])
        assert x.bits == 1 << 126

    def test_set_bits_from_list_multiple_sets(self):
        """Tests if setting multiple bits on the same bitboard yields the expected result"""
        x = Bitboard()
        x.set_bits_from_list([107, 57, 3, 26])
        x.set_bit(57)
        x.set_bit(3)
        x.set_bit(26)
        expected_result = (1 << 107) + (1 << 57) + (1 << 3) + (1 << 26)
        assert x.bits == expected_result


    # Tests négatifs
    def test_set_bits_from_list_invalid_negative(self):
        """Tests if trying to set a negative bit raises an exception"""
        with pytest.raises(ValueError):
            x = Bitboard()
            x.set_bits_from_list([1, 58, 96, -5, 3])

    def test_set_bits_from_list_invalid_positive(self):
        """Tests if trying to set a bit beyond the upper bound raises an exception"""
        with pytest.raises(ValueError):
            x = Bitboard()
            x.set_bits_from_list([8, 64, 21, MAX+5, 87])

    def test_set_bits_from_list_invalid_number(self):
        """Tests if trying to set a bit using a float instead of an integer raises an exception"""
        with pytest.raises(TypeError):
            x = Bitboard()
            x.set_bits_from_list([54, 2.6, 8, 75.1])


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
    # Tests positifs
    def test_bitboard_and_op(self):
        b1 = Bitboard(pow(2, 127) - 1)
        b2 = Bitboard(158762)
        assert b1.and_op(b2).bits == b2.bits

    def test_bitboard_and_op_multiple_bitboards(self):
        b1 = Bitboard(pow(2, 105)
            + pow(2, 85)
            + pow(2, 40)
            - 1)
        b2 = Bitboard(pow(2, 108) - 1)
        b3 = Bitboard(pow(2, 96)
            + pow(2, 25) - 1)
        assert b1.and_op(b2).and_op(b3).bits == (pow(2, 25) - 1)

    def test_bitboard_and_op_empty_intersection(self):
        b1 = Bitboard(485631)
        b2 = Bitboard(pow(2, 124))
        assert b1.and_op(b2).bits == 0

    # Tests négatifs
    def test_bitboard_and_op_invalid(self):
        with pytest.raises(Exception):
            b1 = Bitboard()
            b1.and_op(56)


class TestBitboardOrOp:
    """Test class for the or_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    # Tests positifs
    def test_bitboard_or_op(self):
        b1 = Bitboard(8756912)
        b2 = Bitboard(158762)
        assert b1.or_op(b2).bits == (8756912 | 158762)

    def test_bitboard_or_op_empty_union(self):
        b1 = Bitboard()
        b2 = Bitboard()
        assert b1.or_op(b2).bits == 0

    def test_bitboard_or_op_empty_bitboard_on_bitboard(self):
        b1 = Bitboard()
        b2 = Bitboard(698453)
        assert b1.or_op(b2).bits == 698453

    def test_bitboard_or_op_bitboard_on_empty_bitboard(self):
        b1 = Bitboard(478962)
        b2 = Bitboard()
        assert b1.or_op(b2).bits == 478962

    # Tests négatifs
    def test_bitboard_or_op_invalid(self):
        with pytest.raises(Exception):
            b1 = Bitboard()
            b1.or_op(89964)


class TestBitboardXorOp:
    """Test class for the xor_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    # Tests positifs
    def test_bitboard_xor_op(self):
        b1 = Bitboard(78999153)
        b2 = Bitboard(158762)
        assert b1.xor_op(b2).bits == (78999153 ^ 158762)

    def test_bitboard_xor_op_empty_exclusive_union(self):
        b1 = Bitboard(485631)
        assert b1.xor_op(b1).bits == 0

    def test_bitboard_xor_op_empty_bitboard_on_bitboard(self):
        b1 = Bitboard()
        b2 = Bitboard(58996431)
        assert b1.xor_op(b2).bits == 58996431

    def test_bitboard_xor_op_bitboard_on_empty_bitboard(self):
        b1 = Bitboard(4879)
        b2 = Bitboard()
        assert b1.xor_op(b2).bits == 4879

    # Tests négatifs
    def test_bitboard_and_op_invalid(self):
        with pytest.raises(Exception):
            b1 = Bitboard()
            b1.xor_op(56)


class TestBitboardNotOp:
    # Tests positifs
    def test_bitboard_not_op(self):
        b1 = Bitboard(4789911351)
        assert b1.not_op().bits == pow(2, MAX) - 1 - 4789911351

    def test_bitboard_not_op_twice(self):
        b1 = Bitboard(699431)
        assert b1.not_op().not_op().bits == 699431

    def test_bitboard_not_op_empty_bitboard(self):
        b1 = Bitboard()
        assert b1.not_op().bits == pow(2, MAX) - 1

    # Pas de tests négatifs (aucun domaine de validité)


class TestBitboardLshiftOp:
    # Tests positifs
    def test_bitboard_lshift_op_one(self):
        x = Bitboard(256)
        assert x.lshift_op(1).bits == 512

    def test_bitboard_lshift_op_twenty(self):
        x = Bitboard(1)
        assert x.lshift_op(20).bits == 1048576

    def test_bitboard_lshift_op_empty_bitboard(self):
        x = Bitboard()
        assert x.lshift_op(15).bits == 0

    def test_bitboard_lshift_op_truncate_above_max(self):
        x = Bitboard((2 << MAX-1) + 1)
        assert x.lshift_op(10).bits == 1024

    # Tests négatifs
    def test_bitboard_lshift_op_negative(self):
        with pytest.raises(ValueError):
            x = Bitboard(521)
            x.lshift_op(-5)

    def test_bitboard_lshift_op_number(self):
        with pytest.raises(TypeError):
            x = Bitboard(521)
            x.lshift_op(2.5)


class TestBitboardRshiftOp:
    # Tests positifs
    def test_bitboard_rshift_op_one(self):
        x = Bitboard(256)
        assert x.rshift_op(1).bits == 128

    def test_bitboard_rshift_op_twenty(self):
        x = Bitboard(1048576)
        assert x.rshift_op(20).bits == 1

    def test_bitboard_rshift_op_empty_bitboard(self):
        x = Bitboard()
        assert x.rshift_op(15).bits == 0

    def test_bitboard_rshift_op_truncate_below_min(self):
        x = Bitboard(2 << 8)
        assert x.rshift_op(10).bits == 0

    # Tests négatifs
    def test_bitboard_rshift_op_negative(self):
        with pytest.raises(ValueError):
            x = Bitboard(521)
            x.rshift_op(-5)

    def test_bitboard_rshift_op_number(self):
        with pytest.raises(TypeError):
            x = Bitboard(521)
            x.rshift_op(2.5)


class TestBitboardDilationAllDirections:
    # Tests positifs
    def test_bitboard_dilation_all(self):
        x = Bitboard(1)
        assert x.dilation_all_directions().bits == 1 + 2 + 1024 + 2048

    def test_bitboard_dilation_all_center(self):
        x = Bitboard(0 << 60)
        assert x.dilation_all_directions(). bits == (
            0 << 49  +  0 << 50  +  0 << 59  +  0 << 60  +  0 << 61  +  0 << 70  +  0 << 71)

    def test_bitboard_dilation_all_empty_bitboard(self):
        x = Bitboard()
        assert x.dilation_all_directions().bits == 0


class TestBitboardToIntList:
    # Tests positifs
    def test_bitboard_to_int_list(self):
        x = Bitboard(8 + 256 + 2048 + 65536 + (1 << 57))
        assert x.to_int_list() == [3, 8, 11, 16, 57]
