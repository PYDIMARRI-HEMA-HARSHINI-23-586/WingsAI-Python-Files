class Piece:
    def __init__(self, piece, pos):
        self.piece = piece.lower()
        self.position = pos.lower()

    def get_pos(self, pos):
        x = ord(pos[0]) - ord('a')  
        y = int(pos[1]) - 1        
        return x, y

    def can_attack(self, other):
        x1, y1 = self.get_pos(self.position)
        x2, y2 = self.get_pos(other.position)
        
        dx = abs(x1 - x2)
        dy = abs(y1 - y2)

        if self.piece == 'k': 
            return dx <= 1 and dy <= 1 and (dx != 0 or dy != 0)

        elif self.piece == 'q': 
            return dx == dy or dx == 0 or dy == 0

        elif self.piece == 'r': 
            return dx == 0 or dy == 0

        elif self.piece == 'b':  
            return dx == dy and dx != 0 

        elif self.piece == 'n': 
            return (dx == 1 and dy == 2) or (dx == 2 and dy == 1)

        return False


a = Piece('b', 'h8')
b = Piece('k', 'a1')

print(a.can_attack(b))