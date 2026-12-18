set /p vel=Enter the velocity (1 - 5): 
set /a tempo=700/vel
python tetris.py -ms %tempo%
pause