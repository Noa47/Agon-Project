"""A test case to check the agon_project.model.bitboard module"""
#pylint: disable=compare-to-zero

import pytest

from agon_project.model.bitboard import Bitboard
from agon_project.constants import MAX, MIN

class TestBitboardConstructor:
    """Test class for the constructor of the Bitboard class.
    This method's valid function domain is [[0, 2^121]], or an array of integers between [[0, 121]].
    """
    # Positive tests
    def test_constructor(self):
        """Tests if initializing a bitboard using an array sets its bits correctly."""
        x = Bitboard([1, 3, 5, 7, 9, 11, 13, 15, 17, 19])
        assert x.bits == (pow(2,1) + pow(2,3) + pow(2,5) + pow(2,7) + pow(2,9)
            + pow(2,11) + pow(2,13) + pow(2,15) + pow(2,17) + pow(2,19))

    def test_constructor_empty(self):
        """Tests if initializing a bitboard without using arguments creates an empty bitboard."""
        x = Bitboard()
        assert x.bits == 0

    def test_constructor_max_number(self):
        """Tests if initializing the largest valid square of a bitboard works."""
        x = Bitboard([MAX])
        assert x.bits == pow(2,MAX)

    def test_constructor_new_vs_old(self):
        """Tests if bitboards initialized through the old constructor
        and the new constructors are equal."""
        x = Bitboard([1, 3, 5, 7, 9, 11, 13, 15, 17, 19])
        y = Bitboard(pow(2,1) + pow(2,3) + pow(2,5) + pow(2,7)
            + pow(2,9) + pow(2,11) + pow(2,13) + pow(2,15) + pow(2,17) + pow(2,19))
        assert x.bits == y.bits

    # Negative tests
    def test_constructor_invalid_negative(self):
        """Tests if using the constructor with a negative argument fails."""
        with pytest.raises(Exception):
            Bitboard([-1])

    def test_constructor_invalid_positive(self):
        """Tests if using the constructor with an argument beyond MAX fails."""
        with pytest.raises(Exception):
            Bitboard((1 << MAX) + 1)

    def test_constructor_invalid_argument(self):
        """Tests if using the constructor with an array containing a non-integer argument fails."""
        with pytest.raises(Exception):
            Bitboard([6, 5.8, 87, 36])
        with pytest.raises(Exception):
            Bitboard("hello")

class TestBitboardSetBit:
    """Test class for the set_bit method of the Bitboard class.
    This method's valid function domain is [[0, 121]]
    """
    # Positive tests
    def test_set_bit(self):
        """Tests if setting a bit yields the expected result"""
        x = Bitboard()
        x.set_bit(8)
        assert x.bits == 256

    def test_set_bit_already_set(self):
        """Tests if setting a bit already on yields the expected result"""
        x = Bitboard([3])
        x.set_bit(3)
        assert x.bits == 8

    def test_set_bit_max_valid(self):
        """Tests if setting the maximum bit allowed by the function yields the expected result"""
        x = Bitboard()
        x.set_bit(MAX)
        assert x.bits == pow(2,MAX )

    def test_set_bit_multiple_sets(self):
        """Tests if setting multiple bits on the same bitboard yields the expected result"""
        x = Bitboard()
        x.set_bit(107)
        x.set_bit(57)
        x.set_bit(3)
        x.set_bit(26)
        expected_result = pow(2, 107) + pow(2, 57) + pow(2, 3) + pow(2, 26)
        assert x.bits == expected_result


    # Negative tests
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
    """Test class for the get_bit method of the Bitboard class.
    This method valid function domain is [[0, 121]]
    """
    # Positive tests
    def test_get_bit(self):
        """Tests if using the get bit method on an on-bit works"""
        x = Bitboard([8])
        assert x.get_bit(8) == 1

    def test_get_bit_on_values(self):
        """Tests if using the get_bit method on a bitboard where all bits are on
        returns the correct values."""
        x = Bitboard(pow(2, MAX)-1)
        for i in range(MIN, MAX):
            assert x.get_bit(i) == 1

    def test_get_bit_off_values(self):
        """Tests if using the get bit method on all bits of a bitboard where all bits
        are off works"""
        x = Bitboard()
        for i in range(MIN, MAX):
            assert x.get_bit(i) == 0

    # Negative tests
    def test_get_bit_invalid_negative(self):
        """Tests if using the get bit method with a negative argument fails."""
        with pytest.raises(ValueError):
            x = Bitboard(6452)
            x.get_bit(-5)

    def test_get_bit_invalid_positive(self):
        """Tests if using the get bit method with a positive argument beyond MAX fails."""
        with pytest.raises(ValueError):
            x = Bitboard(6452)
            x.get_bit(MAX + 1)

    def test_get_bit_invalid_number(self):
        """Tests if using the get bit method with a non-integer argument fails."""
        with pytest.raises(TypeError):
            x = Bitboard(1)
            x.get_bit(0.5)


class TestBitboardClearBit:
    """Test class for the clear_bit method of the Bitboard class
    This method valid function domain is [[0, 121]]
    """
    # Positive tests
    def test_clear_bit(self):
        """Tests if clearing a bit yields the expected result"""
        x = Bitboard([3])
        x.clear_bit(3)
        assert x.bits == 0

    def test_clear_bit_already_clear(self):
        """Tests if clearing a bit already on yields the expected result"""
        x = Bitboard([2])
        x.clear_bit(3)
        assert x.bits == 4

    def test_clear_bit_max_valid(self):
        """Tests if clearing the maximum bit allowed by the function yields the expected result"""
        x = Bitboard([MAX])
        x.clear_bit(MAX)
        assert x.bits == 0

    def test_clear_bit_multiple_clears(self):
        """Tests if clearing multiple bits on the same bitboard yields the expected result"""
        x = Bitboard([115,96,27, 6])
        x.clear_bit(115)
        x.clear_bit(96)
        x.clear_bit(27)
        assert x.bits == pow(2, 6)


    # Negative tests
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
    # Positive tests
    def test_bitboard_and_op(self):
        """Tests if using the and_op operation on two identical bitboards works as expected."""
        b1 = Bitboard([5])
        b2 = Bitboard(32)
        assert b1.and_op(b2).bits == b2.bits

    def test_bitboard_and_op_multiple_bitboards(self):
        """Tests if using chaining and operations on three arbitrary bitboards works as expected."""
        b1 = Bitboard(pow(2, 105)
            + pow(2, 85)
            + pow(2, 40)
            - 1)
        b2 = Bitboard(pow(2, 108) - 1)
        b3 = Bitboard(pow(2, 96)
            + pow(2, 25) - 1)
        assert b1.and_op(b2).and_op(b3).bits == (pow(2, 25) - 1)

    def test_bitboard_and_op_empty_intersection(self):
        """Tests if using the and operation on two bitboards with no common value creates a bitboard
        with no on-bit."""
        b1 = Bitboard([7])
        b2 = Bitboard(pow(2, 8))
        assert b1.and_op(b2).bits == 0

    # Negative tests
    def test_bitboard_and_op_invalid(self):
        """Tests if using the and operation using a non-bitboard argument fails."""
        with pytest.raises(Exception):
            b1 = Bitboard()
            b1.and_op(56)


class TestBitboardOrOp:
    """Test class for the or_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    # Positive tests
    def test_bitboard_or_op(self):
        """Tests if using the or operation on two arbitrary bitboard works as expected."""
        b1 = Bitboard(8756912)
        b2 = Bitboard(158762)
        assert b1.or_op(b2).bits == (8756912 | 158762)

    def test_bitboard_or_op_empty_union(self):
        """Tests if using the or operation on two disjoint arbitrary bitboard
        turns it into an empty bitboard."""
        b1 = Bitboard()
        b2 = Bitboard()
        assert b1.or_op(b2).bits == 0

    def test_bitboard_or_op_empty_bitboard_on_bitboard(self):
        """Tests if using the xor operation from an empty bitboard using an arbitrary bitboard
        works as expected."""
        b1 = Bitboard()
        b2 = Bitboard(698453)
        assert b1.or_op(b2).bits == 698453

    def test_bitboard_or_op_bitboard_on_empty_bitboard(self):
        """Tests if using the xor operation from an arbitrary bitboard using an empty bitboard
        works as expected."""
        b1 = Bitboard(478962)
        b2 = Bitboard()
        assert b1.or_op(b2).bits == 478962

    # Negative tests
    def test_bitboard_or_op_invalid(self):
        """Tests if using the or operation using a non-bitboard argument fails."""
        with pytest.raises(Exception):
            b1 = Bitboard()
            b1.or_op(89964)


class TestBitboardXorOp:
    """Test class for the xor_op method of the Bitboard class.
    This method is defined for two valid bitboards."""
    # Positive tests
    def test_bitboard_xor_op(self):
        """Tests if using the xor operation on two arbitrary bitboard works as expected."""
        b1 = Bitboard(78999153)
        b2 = Bitboard(158762)
        assert b1.xor_op(b2).bits == (78999153 ^ 158762)

    def test_bitboard_xor_op_empty_exclusive_union(self):
        """Tests if using the xor operation on an arbitrary bitboard and itself
        turns it into an empty bitboard."""
        b1 = Bitboard(485631)
        assert b1.xor_op(b1).bits == 0

    def test_bitboard_xor_op_empty_bitboard_on_bitboard(self):
        """Tests if using the xor operation from an empty bitboard using an arbitrary bitboard
        works as expected."""
        b1 = Bitboard()
        b2 = Bitboard(58996431)
        assert b1.xor_op(b2).bits == 58996431

    def test_bitboard_xor_op_bitboard_on_empty_bitboard(self):
        """Tests if using the xor operation from an arbitrary bitboard using an empty bitboard
        works as expected."""
        b1 = Bitboard(4879)
        b2 = Bitboard()
        assert b1.xor_op(b2).bits == 4879

    # Negative tests
    def test_bitboard_xor_op_invalid(self):
        """Tests if using the xor operation using a non-bitboard argument fails."""
        with pytest.raises(Exception):
            b1 = Bitboard()
            b1.xor_op(56)


class TestBitboardNotOp:
    """Test class for the not_op method of the Bitboard class.
    This method is defined for a valid bitboard."""
    # Positive tests
    def test_bitboard_not_op(self):
        """Tests if using the not operation on an arbitrary bitboard."""
        b1 = Bitboard(4789911351)
        assert b1.not_op().bits == pow(2, MAX) - 1 - 4789911351

    def test_bitboard_not_op_twice(self):
        """Tests if using the not operation twice in a row on an arbitrary bitboard
        reverts back to the original state."""
        b1 = Bitboard(699431)
        assert b1.not_op().not_op().bits == 699431

    def test_bitboard_not_op_empty_bitboard(self):
        """Tests if using the not operation on an empty bitboard turns every off-bits
        to on-bits."""
        b1 = Bitboard()
        assert b1.not_op().bits == pow(2, MAX) - 1

    # Pas de Negative tests (aucun domaine de validité)


class TestBitboardLshiftOp:
    """Test class for the lshift_op method of the Bitboard class.
    This method valid function domain is [[0, +infinite[["""
    # Positive tests
    def test_bitboard_lshift_op_one(self):
        """Tests if using the lshift operation once on a bitboard with a single
        bit set works as expected."""
        x = Bitboard(256)
        assert x.lshift_op(1).bits == 512

    def test_bitboard_lshift_op_twenty(self):
        """Tests if using the lshift operation 20 times on a bitboard with a single
        bit set works as expected."""
        x = Bitboard(1)
        assert x.lshift_op(20).bits == 1048576

    def test_bitboard_lshift_op_empty_bitboard(self):
        """Tests if using the lshift operation once on an empty bitboard works as expected."""
        x = Bitboard()
        assert x.lshift_op(15).bits == 0

    def test_bitboard_lshift_op_truncate_above_max(self):
        """Tests if using the lshift operation on a non-empty bitboard truncates values
        that would go over the maximum allowed."""
        x = Bitboard((1 << MAX-1) + 1)
        assert x.lshift_op(10).bits == 1024

    # Negative tests
    def test_bitboard_lshift_op_negative(self):
        """Tests if using a negative number as the argument fails."""
        with pytest.raises(ValueError):
            x = Bitboard(521)
            x.lshift_op(-5)

    def test_bitboard_lshift_op_number(self):
        """Tests if using a non-integer value as the argument fails."""
        with pytest.raises(TypeError):
            x = Bitboard(521)
            x.lshift_op(2.5)


class TestBitboardRshiftOp:
    """Test class for the rshift_op method of the Bitboard class.
    This method valid function domain is [[0, +infinite[["""
    # Positive tests
    def test_bitboard_rshift_op_one(self):
        """Tests if using the rshift operation once on a bitboard with a single
        bit set works as expected."""
        x = Bitboard(256)
        assert x.rshift_op(1).bits == 128

    def test_bitboard_rshift_op_twenty(self):
        """Tests if using the rshift operation 20 times on a bitboard with a single
        bit set works as expected."""
        x = Bitboard(1048576)
        assert x.rshift_op(20).bits == 1

    def test_bitboard_rshift_op_empty_bitboard(self):
        """Tests if using the rshift operation on an empty bitboard works as expected."""
        x = Bitboard()
        assert x.rshift_op(15).bits == 0

    def test_bitboard_rshift_op_truncate_below_min(self):
        """Tests if using the rshift operation on a non-empty bitboard truncates values
        that would go below 0."""
        x = Bitboard(1 << 8)
        assert x.rshift_op(10).bits == 0

    # Negative tests
    def test_bitboard_rshift_op_negative(self):
        """Tests if using a negative number as the argument fails."""
        with pytest.raises(ValueError):
            x = Bitboard(521)
            x.rshift_op(-5)

    def test_bitboard_rshift_op_number(self):
        """Tests if using a non-integer value as the argument fails."""
        with pytest.raises(TypeError):
            x = Bitboard(521)
            x.rshift_op(2.5)


class TestBitboardDilationAllDirections:
    """Test class for the dilation_all method of the Bitboard class.
    This method is defined for a valid bitboard."""
    # Positive tests
    def test_bitboard_dilation_all(self):
        """Tests if using the dilation on a bitboard where the
        only on-bit is at index 1 works as expected."""
        x = Bitboard(1)
        assert x.dilation_all_directions().bits == Bitboard([0, 1, 11, 12]).bits

    def test_bitboard_dilation_all_center(self):
        """Tests if using the dilation on a bitboard where the
        only on-bit is at index 60 (board center) works as expected."""
        x = Bitboard(0 << 60)
        assert x.dilation_all_directions(). bits == (
            0 << 48  +  0 << 49  +  0 << 59  +  0 << 60  +  0 << 61  +  0 << 71  +  0 << 72)

    def test_bitboard_dilation_all_empty_bitboard(self):
        """Tests if using the dilation on an empty bitboard does not change it."""
        x = Bitboard()
        assert x.dilation_all_directions().bits == 0


class TestBitboardToIntList:
    """Test class for the to_int method of the Bitboard class.
    This method is defined for a valid bitboard."""
    # Positive tests
    def test_bitboard_to_int_list(self):
        """Tests if the integer array returned by the function is correct."""
        x = Bitboard(8 + 256 + 2048 + 65536 + (1 << 57))
        assert x.to_int_list() == [3, 8, 11, 16, 57]
