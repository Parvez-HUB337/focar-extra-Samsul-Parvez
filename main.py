import time
from focar import move_forward, turn_right, stop

def main():
    time.sleep(1)
    move_forward(2.0)
    turn_right(0.45)
    stop()

if __name__ == "__main__":
    main()