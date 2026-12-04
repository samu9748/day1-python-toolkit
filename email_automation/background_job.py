import threading
import time

def background_task():
    for i in range(1, 6):
        print(f"Background Job Running: {i}")
        time.sleep(5)

def main_task():
    for i in range(1, 6):
        print(f"Main Program Running: {i}")
        time.sleep(1)

print("Program Started!")

# Background thread
thread = threading.Thread(target=background_task)
thread.start()

# Main program
main_task()

thread.join()

print("All Tasks Completed!")