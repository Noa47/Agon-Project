"""A test case to check the agon_project.model.board module"""

import pytest

from agon_project.model.board.Bitboard import *

def test_constructor(capfd):
    """Test the hello function"""
    x = Bitboard()
    assert(x.bits == 0)

def test_setBit():
    x = Bitboard()
    x.setBit(0)
    assert(x.bits==1)
    x.setBit(3)
    assert(x.bits == 9)
    
def test_getBit():
    x = Bitboard()
    assert(x.getBit(4) == 0)
    x.setBit(10)
    assert(x.getBit(10)== 1)
    
def test_clearBit():
    x = Bitboard()
    x.setBit(10)
    assert(x.getBit(10) == 1)
    x.clearBit(10)
    assert(x.getBit(10) == 0)
