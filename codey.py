from event import dispatch

class Display:
    def show(self, msg):
        print(msg)
    def show_image(self, msg):
        print(msg)
    def clear(self):
        pass
        
display = Display()

def broadcast(*args, **kwargs):
    dispatch(*args, **kwargs)