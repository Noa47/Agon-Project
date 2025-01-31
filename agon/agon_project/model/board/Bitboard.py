MAX = 127
MIN = 0

class Bitboard:
  
    def __init__(self):
        """
        Instanciate an empty bitboard object"""
        self.bits = 0
    
    def setBit(self, index: int) -> None:
        """
        Mutable method, changes the object's value, be careful"""
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
        self.bits |= (1 << index)

    def getBit(self, index: int) -> int:
        """
        Returns the value of the bit at given index. 
        
        Assumes given value is in bounds of the board ( 0 - 127)"""
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
        return (self.bits >> index) & 1
    
    def clearBit(self, index: int) -> None:
        if index > MAX or index < MIN:
            raise ValueError("Must be between 0 and 127 included")
        self.bits &= ~(1 << index)
        
    def __repr__(self) -> str:
        """Return a string representation of the bitboard as a binary string."""
        return f"{bin(self.bits)[2:].zfill(127)}"
    
    

        
