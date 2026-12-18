from numpy import array, zeros, flip

class Piece():
    def __init__(self):
        self.form = array([0])
        self.pos = (0, 0)

    def __str__(self):
        text = ''
        for line in self.form:
            text += f'{line}\n'
        return text
    
    def rotate_clockwise(self):
        shape = self.form.shape
        rotated = zeros((shape[1], shape[0]), dtype=int)

        for i in range(len(rotated)):
            rotated[i, :] = flip(self.form[:, i])
        self.form = rotated

    def rotate_anti_clockwise(self):
        shape = self.form.shape
        rotated = zeros((shape[1], shape[0]), dtype=int)

        for j in range(len(rotated[0])):
            rotated[:, j] = flip(self.form[j, :])
        self.form = rotated

    def reverse(self):
        self.form = flip(self.form, 1)

class I(Piece):
    def __init__(self):
        super().__init__()
        self.form = array([
            [1, 1, 1, 1]
        ])
        self.pos = (4, 0)

class L(Piece):
    def __init__(self):
        super().__init__()
        self.form = array([
            [1, 1, 1],
            [0, 0, 1],
        ])
        self.pos = (5, 0)
        
class reverse_L(L):
    def __init__(self):
        super().__init__()
        self.reverse()

class S(Piece):
    def __init__(self):
        super().__init__()
        self.form = array([
            [0, 1, 1],
            [1, 1, 0],
        ])
        self.pos = (5, 0)

class reverse_S(S):
    def __init__(self):
        super().__init__()
        self.reverse()

class T(Piece):
    def __init__(self):
        super().__init__()
        self.form = array([
            [1, 1, 1],
            [0, 1, 0]
        ])
        self.pos = (5, 0)

class O(Piece):
    def __init__(self):
        super().__init__()
        self.form = array([
            [1, 1],
            [1, 1]
        ])
        self.pos = (5, 0)