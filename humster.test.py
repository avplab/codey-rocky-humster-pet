import threading
from humster5 import codey

def press_buttons():
    while True:
        key = input()
        if key == 'a':
            codey.broadcast('button_a_pressed')
        if key == 'b':
            codey.broadcast('button_b_pressed')
        if key == 'c':
            codey.broadcast('button_c_pressed')
        if key == 's':
            codey.broadcast('shaked')

t2 = threading.Thread(target = press_buttons)
t2.start()

codey.broadcast('start')

t2.join()

print("Humster started!")
