import threading

# Create a lock object for synchronization
lock = threading.Lock()
def print_square(num):
    with lock:
        print(f"Square of {num} is {num ** 2}")
def print_cube(num):
    with lock:
        print(f"Cube of {num} is {num ** 3}")
num_list = [2, 3, 4]
threads = []
for n in num_list:
    t1 = threading.Thread(target=print_square, args=(n,))
    t2 = threading.Thread(target=print_cube, args=(n,))
    threads.extend([t1, t2])
# Start all threads
for t in threads:
    t.start()
# Wait for all threads to finish
for t in threads:
    t.join()
