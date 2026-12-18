import os
import sys
import msvcrt

from numpy import zeros, any, sum, where, delete, append
from random import choice
from time import sleep, time

from pieces import *

BOARD_WIDTH = 10
BOARD_HEIGHT = 20

def update_display(game):
    sys.stdout.write("\x1b[H")
    sys.stdout.write(str(game))
    sys.stdout.flush()

class Tetris():
    def __init__(self):
        self.running = False
        self.board = zeros((BOARD_HEIGHT+1, BOARD_WIDTH+2), dtype=int)
        self.board[-1] += 1
        self.board[:-1, 0] += 1
        self.board[:-1, -1] += 1
        self.pieces = [I, L, reverse_L, S, reverse_S, T, O]

    def __str__(self):
        displayed_matrix = ' '
        displayed_matrix += '—'*BOARD_WIDTH*2
        displayed_matrix += '\n'
        for i in range(BOARD_HEIGHT):
            for j in range(1, BOARD_WIDTH+1):
                if j == 1:
                    displayed_matrix += '|'

                if self.board[i][j]:
                    displayed_matrix += '* '
                else:
                    displayed_matrix += '  '

                if j == BOARD_WIDTH:
                    displayed_matrix += '|'
            displayed_matrix += '\n'
        displayed_matrix += ' '
        displayed_matrix += '—'*BOARD_WIDTH*2
        return displayed_matrix

    def choose_piece(self):
        return choice(self.pieces)()

    def read_move(self):
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key == '\r':
                return 'rot'

            elif key == '\x1b':
                self.running = False

            elif key in ['\x00', '\xe0']:
                valid_keys = {'P': 'd', 'M': 'r', 'K': 'l'}
                direction = msvcrt.getwch()

                if direction in valid_keys:
                    return valid_keys[direction]
        return None

    def collision(self):
        return any(self.board > 1)
        
    def place(self):
        x = self.p.pos[0]
        y = self.p.pos[1]
        dy = self.p.form.shape[0]
        dx = self.p.form.shape[1]

        self.board[y:y+dy, x:x+dx] += self.p.form
        if self.collision():
            self.board[y:y+dy, x:x+dx] -= self.p.form
            self.running = False
            return False
        return True
    
    def move(self, direction=''):
        x = self.p.pos[0]
        y = self.p.pos[1]
        dy = self.p.form.shape[0]
        dx = self.p.form.shape[1]

        keys = {
            'r':   ( 1, 0),
            'l':   (-1, 0),
            'd':   ( 0, 1),
            'rot': ( 0, 0)
        }

        if direction in keys:
            h = keys[direction]
            
            self.board[y:y+dy, x:x+dx] -= self.p.form
            if direction == 'rot':
                dx, dy = dy, dx
                if x+dx <= BOARD_WIDTH+1 and y+dy <= BOARD_HEIGHT:
                    self.p.rotate_clockwise()
                else:
                    self.board[y:y+dx, x:x+dy] += self.p.form
                    return False
            self.board[y+h[1]:y+h[1]+dy, x+h[0]:x+h[0]+dx] += self.p.form

            if self.collision():
                self.board[y+h[1]:y+h[1]+dy, x+h[0]:x+h[0]+dx] -= self.p.form
                if direction == 'rot':
                    dx, dy = dy, dx
                    self.p.rotate_anti_clockwise()
                self.board[y:y+dy, x:x+dx] += self.p.form
                return False
            else:
                self.p.pos = (x+h[0], y+h[1])
        return True
    
    def clear_line(self):
        full_line = where(sum(self.board[:-1], 1) == BOARD_WIDTH+2)[0]
        if len(full_line) > 0:
            self.board = delete(self.board, full_line, 0)
            self.board = append(zeros((len(full_line), BOARD_WIDTH+2), dtype=int), self.board, 0)
            self.board[:len(full_line), 0] += 1
            self.board[:len(full_line), -1] += 1
    
    def run(self, tempo=500):
        self.running = True
        while self.running:
            # Initialize piece
            self.p = self.choose_piece()
            self.running = self.place()

            # Fall
            falling = True
            while falling and self.running:
                update_display(self)
                last_fall = time()
                touch_ground = False

                # Check command movements
                while (time() - last_fall < tempo/1000):
                    movement = self.read_move()
                    if movement is not None:
                        moved = self.move(movement)
                        if movement == 'd':
                            touch_ground = not moved
                        update_display(self)
                        if touch_ground:
                            break
                    sleep(0.005)

                falling = self.move('d')

            # Clear line
            self.clear_line()
        print('\nGame Over!')



def main():
    os.system('cls')
    sys.stdout.write("\x1b[?25l")
    args = sys.argv[1:]
    tempo = 500
    if len(args) > 0 and args[0] == '-ms':
        tempo = int(args[1])

    t = Tetris()
    try:
        t.run(tempo)
    finally:
        sys.stdout.write("\x1b[?25h")


if __name__ == '__main__':
    main()