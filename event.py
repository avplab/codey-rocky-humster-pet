import threading

class Event:
    __h = {}
    
    def __add(self, event, handler):
        if event not in self.__h:
            self.__h[event] = []
        self.__h[event].append(handler)
        # self.__h[event].append(threading.Thread(target=handler))
    
    def shaked(self, f):
        self.__add('shaked', f)
        return f
        
    def button_a_pressed(self, f):
        self.__add('button_a_pressed', f)
        return f

    def button_b_pressed(self, f):
        self.__add('button_b_pressed', f)
        return f

    def button_c_pressed(self, f):
        self.__add('button_c_pressed', f)
        return f

    def start(self, f):
        self.__add('start', f)
        return f
        
    def received(self, event):
        def received_decorated(f):
            self.__add(event, f)
            return f
        return received_decorated

    def dispatch(self, event, *args, **kwargs):
        trs = []
        for h in self.__h[event]:
            # h(*args, **kwargs)
            trs.append(threading.Thread(target=h))
        for h in trs:
            h.start()
        # for h in trs:
        #     h.join()
 
__event = Event()

shaked = __event.shaked
button_a_pressed = __event.button_a_pressed
button_b_pressed = __event.button_b_pressed
button_c_pressed = __event.button_c_pressed
start = __event.start
received = __event.received
dispatch = __event.dispatch


