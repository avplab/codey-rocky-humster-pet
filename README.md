# Humster: Virtual Pet for Codey Rocky

Humster is a virtual hamster pet game for the Codey Rocky robot. Inspired by Tamagotchi, it simulates a digital pet that you must care for by feeding, playing, walking, and healing. The hamster's mood and health change over time and in response to your actions.

## Features

- **Multiple States:** Sleep, eat, poop, play, walk, sick, idle, and dead.
- **Health System:** The hamster's HP increases or decreases based on care.
- **Animations:** Each state displays a unique animation on Codey Rocky's LED matrix.
- **User Interaction:** Use Codey Rocky's buttons and shake gesture to interact.
- **Clock & Screens:** Switch between pet, health, and clock screens.

## Controls

- **Button A:** Show clock or add 1 hour.
- **Button B:** Add 1 minute to the clock.
- **Button C:** Show health, clean poop, feed, play, walk, or heal (depending on hamster's state).
- **Shake:** Wake up the hamster or return to pet screen.

## How to Upload to Codey Rocky

1. **Install mBlock 5**  
   Download and install [mBlock 5](https://mblock.makeblock.com/en-us/download/) on your computer.

2. **Connect Codey Rocky**  
   Connect your Codey Rocky to your computer via USB.

3. **Open Python Editor**  
   In mBlock 5, switch to the Python editor.

4. **Copy the Code**  
   Copy the contents of `humster5.py` into the editor.

5. **Upload the Code**  
   Click the "Upload" button to transfer the code to your Codey Rocky.

6. **(Optional) Testing**  
   You can use `humster.test.py` to simulate button presses and test the logic on your computer.

## File Structure

- `humster5.py` — Main virtual pet logic for Codey Rocky.
- `humster.test.py` — Test harness for simulating events on a computer.

## Requirements

- Codey Rocky robot
- mBlock 5 software

---

Enjoy your virtual hamster!