import codey, event, time, random, math

class HumsterState:
    IDLE = '0'
    POOP = '1'
    WANT_EAT = '2'
    WANT_PLAY = '3'
    WANT_WALK = '4'
    SICK = '5'
    SLEEP = '6'
    WALK = '7'
    PLAY = '8'
    DIED = '9'

class Humster:

    hp = 100
    state = set()
    busy = 0
    __events = {
        HumsterState.POOP: -1,
        HumsterState.SLEEP: -1,
        HumsterState.SICK: -1,
        HumsterState.WANT_EAT: -1,
        HumsterState.WANT_PLAY: -1,
        HumsterState.WANT_WALK: -1,
    }
    
    def action(self, busy = None, is_in = None, do = None, finish = None, done = None, duration = 0, force = False):
        if busy != None:
            return self.busy > 0 and busy in self.state

        if is_in != None:
            return is_in in self.state

        if do != None:
            if force == True:
                self.state.clear()
            self.state.add(do)
            self.busy = duration

        if done != None:
            if force == True:
                self.state.clear()
            else:
                self.state.discard(done)

        if finish != None:
            if force == True:
                self.state.clear()
            else:
                self.state.discard(finish)
            self.busy = 0

        if done == HumsterState.WANT_EAT:
            self.__change_hp(1)
        if done == HumsterState.SICK:
            self.__change_hp(1)

    def __change_hp(self, val):
        self.hp = min(100, max(0, self.hp + val))
        


    def __pick_event(self, evt_cnt, time_from, time_to, evt, tick):
        if tick < time_from or tick > time_to or evt_cnt <= 0:
            self.__events[evt] = -1
            return
        #  evt_cnt = min + Math.floor(Math.random() * (max - min + 1));
        range = math.floor(( time_to - time_from ) / evt_cnt)
    
        tick_range_num = math.floor((tick - time_from) / range)
        range_from = time_from + math.floor(tick_range_num * range)
        range_to = range_from + range
        
        if self.__events[evt] >= range_from and self.__events[evt] < range_to:
            return

        self.__events[evt] = tick + random.randint(0, range_to - tick - 1)
        

    def process_events(self, ts):
        day_from, day_to = [8 * 3600, 22 * 3600]
        # it should sleep all night, no other events
        if ts >= 0 and ts < day_from:
            self.action(force = True, do = HumsterState.SLEEP, duration = day_from - ts)
            return
        if ts >= day_to and ts < 86400:
            self.action(force = True, do = HumsterState.SLEEP, duration = day_from + 86400 - ts)
            return
    
        # when playing or walking no other events
        if self.action(busy = HumsterState.WALK) or self.action(busy = HumsterState.PLAY):
            return

        # when sleep no other events
        if self.action(busy = HumsterState.SLEEP):
            return
        
        # pick sleep event
        self.__pick_event(3, day_from, day_to, HumsterState.SLEEP, ts)
        if self.__events[HumsterState.SLEEP] == ts:
            self.action(force = True, do = HumsterState.SLEEP, duration = random.randint(5 * 60, 15 * 60))
            return

        self.__pick_event(10, day_from, day_to, HumsterState.WANT_EAT, ts)
        self.__pick_event(10, day_from, day_to, HumsterState.POOP, ts)
        self.__pick_event(1, day_from, day_to, HumsterState.SICK, ts)
        
        if self.__events[HumsterState.WANT_EAT] == ts:
            self.action(do = HumsterState.WANT_EAT)
            self.__change_hp(-1)
        
        if self.__events[HumsterState.POOP] == ts:
            self.action(do = HumsterState.POOP)
            self.__change_hp(-1)

        if self.__events[HumsterState.SICK] == ts:
            self.action(do = HumsterState.SICK)
            self.__change_hp(-2)
        
        # when sick, no play or walk    
        if self.action(is_in = HumsterState.SICK):
            return
        
        if self.action(busy = HumsterState.WANT_PLAY) or self.action(busy = HumsterState.WANT_WALK):
            return

        self.__pick_event(5, day_from, day_to, HumsterState.WANT_PLAY, ts)
        if self.__events[HumsterState.WANT_PLAY] == ts:
            self.action(do = HumsterState.WANT_PLAY, duration = 360)
            return

        self.__pick_event(5, day_from, day_to, HumsterState.WANT_WALK, ts)
        if self.__events[HumsterState.WANT_WALK] == ts:
            self.action(do = HumsterState.WANT_WALK, duration = 360)
            return

    def process(self, ts):
        if self.hp <= 0:
            self.action(do = HumsterState.DIED, force = True)
            self.action(do = HumsterState.POOP)
            return

        self.process_events(ts)

        if self.busy > 0:
            self.busy -= 1
            if self.busy == 0:
                if self.action(is_in = HumsterState.SLEEP):
                    self.action(finish = HumsterState.SLEEP)
                    self.__change_hp(2)
                if self.action(is_in = HumsterState.PLAY):
                    self.action(finish = HumsterState.PLAY)
                    self.__change_hp(1)
                if self.action(is_in = HumsterState.WALK):
                    self.action(finish = HumsterState.WALK)
                    self.__change_hp(1)
                if self.action(is_in = HumsterState.WANT_PLAY):
                    self.action(finish = HumsterState.WANT_PLAY)
                    self.__change_hp(-1)
                if self.action(is_in = HumsterState.WANT_WALK):
                    self.action(finish = HumsterState.WANT_WALK)
                    self.__change_hp(-1)
        
        if len(self.state) == 0:
            self.action(do = HumsterState.IDLE)
        elif len(self.state) > 1:
            self.action(done = HumsterState.IDLE)

    # def __str__(self):
    #     return f'state={self.state}, hp={self.hp}'
        
class Screen:
    HUMSTER = 1
    HEALTH = 2
    CLOCK = 3
    STAND_BY = 4

    __screen = HUMSTER
    __prev_screen = None
    __delay = 0
    __timeout = 0

    def active(self, screen = None, delay = 0, prev_screen = None):
        if screen != None:
            if delay > 0:
                self.__prev_screen = self.__screen if prev_screen == None else prev_screen
            self.__delay = delay
            self.__timeout = delay
            self.__screen = screen
        return self.__screen

    def prolong(self, delay = 0):
        self.__timeout = delay if delay > 0 else self.__delay
    
    def permanent(self):
        return self.__prev_screen == None

    def process(self, delta = 1):
        if self.__timeout > 0:
            self.__timeout -= delta
        elif self.__prev_screen != None:
            self.__screen = self.__prev_screen
            self.__prev_screen = None


class Animation:

    playing = False
    active_frame = 0
    frame_time = 0

    def __init__(self, speed = 1, frames = []):
        self.frames_count = len(frames)
        self.frames = frames
        self.speed = speed * 1000

    def play(self):
        if self.playing == False:
            self.playing = True
            self.active_frame = 0

    def stop(self):
        if self.playing == True:
            self.playing = False

    def process(self, delta):
        if self.playing == True and self.frames_count > 0:

            codey.display.show_image(self.frames[self.active_frame])

            self.frame_time += delta
            if self.frame_time >= self.speed:
                self.frame_time = 0
                self.active_frame = (self.active_frame + 1) % self.frames_count

class Clock:
    secs = 0
    
    def add(self, secs = 0):
        self.secs = (self.secs + secs) % 86400

    def __str__(self):
        hours = math.floor(self.secs / 3600) % 24
        mins = math.floor(self.secs / 60) % 60
        return str(hours) + ':' + str(mins)


def process_humster_state():
    global humster_state_idx, humster_state, humster_state_duration
    
    humster_states = list(humster.state)

    try:
        humster_state_idx = humster_states.index(humster_state)
    except ValueError:
        humster_state_duration = 0

    if humster_state_duration == 0:
        humster_state_idx = (humster_state_idx + 1) % len(humster_states)
        animations[humster_state].stop() 
        
    humster_state = humster_states[humster_state_idx]
    animations[humster_state].play()

    # rotate states every 10 sec 
    humster_state_duration = (humster_state_duration + 1) % 10



clock = Clock()
screen = Screen()
humster = Humster()
humster_state = HumsterState.SLEEP
humster_state_idx = 0
humster_state_duration = 0

STANDBY_TIMEOUT = 120
CLOCK_SCREEN_TIMEOUT = 3
HP_SCREEN_TIMEOUT = 3

animations = {
    HumsterState.IDLE: Animation(frames = ["0000003c3c000602040206003c3c0000"]),
    HumsterState.POOP: Animation(frames = ["00000000512b03a75703091400000000"]),
    HumsterState.SICK: Animation(frames = ["04020478780002442442007878020102"]),
    HumsterState.SLEEP: Animation(frames = ["00003030303008080c30303030000000"]),
    HumsterState.PLAY: Animation(frames = ["0018202020201b010219232020201800"]),
    HumsterState.WALK: Animation(frames = ["0018202020201b010219232020201800"]),
    HumsterState.DIED: Animation(frames = ["00885020508902020201885020508800"]),
    HumsterState.WANT_EAT: Animation(frames = ["000000787800040e0e04007878000000"]),
    HumsterState.WANT_PLAY: Animation(frames = ["000000003c4e8d8d9df9723c00000000"]),
    HumsterState.WANT_WALK: Animation(frames = ["1030321206062662200020a870fc70a8"])
}

@event.shaked
def on_shaked():
    if screen.active() == Screen.STAND_BY:
        screen.active(Screen.HUMSTER, delay = STANDBY_TIMEOUT)

    if screen.active() == Screen.HUMSTER:
        if humster.action(busy = HumsterState.SLEEP):
            humster.action(finish = HumsterState.SLEEP)

@event.button_a_pressed
def on_button_a_pressed():
    if screen.active() == Screen.CLOCK:
        clock.add(3600)
        screen.prolong()

    if screen.active() == Screen.STAND_BY:
        screen.active(Screen.HUMSTER, STANDBY_TIMEOUT)
    else:
        screen.active(Screen.CLOCK, CLOCK_SCREEN_TIMEOUT, Screen.HUMSTER)

@event.button_b_pressed
def on_button_b_pressed():
    if screen.active() == Screen.STAND_BY:
        screen.active(Screen.HUMSTER, delay = STANDBY_TIMEOUT)

    if screen.active() == Screen.CLOCK:
        clock.add(60)
        screen.prolong()

@event.button_c_pressed
def on_button_c_pressed():
    if screen.active() == Screen.STAND_BY:
        screen.active(Screen.HUMSTER, delay = STANDBY_TIMEOUT)
        return

    if screen.active() in [Screen.CLOCK, Screen.HEALTH]:
        screen.active(Screen.HUMSTER, delay = STANDBY_TIMEOUT, prev_screen = Screen.STAND_BY)
        return

    if screen.active() == Screen.HUMSTER:
        if humster_state == HumsterState.DIED:
            return
        if humster_state in [HumsterState.SLEEP, HumsterState.IDLE]:
            screen.active(Screen.HEALTH, delay = HP_SCREEN_TIMEOUT)
            return
        if humster_state == HumsterState.POOP:
            humster.action(done = HumsterState.POOP)
        if humster_state == HumsterState.WANT_EAT:
            humster.action(done = HumsterState.WANT_EAT)
        if humster_state == HumsterState.WANT_PLAY:
            humster.action(do = HumsterState.PLAY, finish = HumsterState.WANT_PLAY, duration = random.randint(5 * 60, 15 * 60))
        if humster_state == HumsterState.WANT_WALK:
            humster.action(do = HumsterState.WALK, finish = HumsterState.WANT_WALK, duration = random.randint(5 * 60, 15 * 60))
        if humster_state == HumsterState.SICK:
            humster.action(done = HumsterState.SICK)
    
def process_sec():
    clock.add(1)

    if screen.active() == Screen.STAND_BY:
        humster.process(clock.secs)
        codey.display.clear()

    if screen.active() == Screen.HUMSTER:
        humster.process(clock.secs)
        process_humster_state()
        # force to standby from humster
        if screen.permanent() == True:
            screen.active(Screen.HUMSTER, STANDBY_TIMEOUT, Screen.STAND_BY)

    screen.process()

def process(ts, delta):
    if screen.active() == Screen.CLOCK:
        codey.display.show(str(clock))
    
    if screen.active() == Screen.HUMSTER:
        animations[humster_state].process(delta)

    if screen.active() == Screen.HEALTH:
        codey.display.show(humster.hp)

__prev_ts = 0
__timestamp = 0
@event.received('tick')
def on_tick_received():
    global __prev_ts
    process(__timestamp, __timestamp - __prev_ts)
    __prev_ts = __timestamp

@event.received('tick')
def __on_tick_received():
    time.sleep(1)
    process_sec()

@event.start
def __on_start():
    global __timestamp
    
    # codey.display.show("hello")
    humster.action(do = HumsterState.SLEEP, duration = 8)

    fps = 25
    refresh_rate = 1 / fps
    timeframe = 1000 / fps
    while True:
        codey.broadcast('tick')
        time.sleep(refresh_rate)
        __timestamp += timeframe
