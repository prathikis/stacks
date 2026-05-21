```python
"""
MULTITHREADING WORKFLOW IN PYTHON
================================
This program demonstrates:
1. Creating threads
2. Running tasks concurrently
3. Using start()
4. Using join()
5. Understanding thread execution flow
6. How sleep() interacts with the GIL
--------------------------------------------------
WHY MULTITHREADING?
--------------------------------------------------
Normally, Python executes code sequentially:
Task 1 -> finishes completely
Task 2 -> starts afterward
This can waste time when tasks spend time waiting
(for example: API calls, file handling, sleep, DB calls).
Multithreading allows multiple tasks to run concurrently.
--------------------------------------------------
MODULES USED
--------------------------------------------------
time
    Provides sleep() function.
threading
    Provides Thread class for creating threads.
"""
import time
import threading
"""
--------------------------------------------------
TASK FUNCTION
--------------------------------------------------
This function represents the work each thread performs.
Workflow:
    - Loop 5 times
    - Print "Running"
    - Sleep for 2 seconds
Important:
    time.sleep() pauses the current thread.
During sleep:
    - CPU becomes free
    - GIL is released
    - Another thread can execute
This is why threading works efficiently here.
"""
def task():
    """
    Loop executes 5 times.
    "_" means loop variable is not needed.
    """
    for _ in range(5):
        """
        Print current task status.
        Since multiple threads run this function,
        output order may vary depending on
        thread scheduling by OS.
        """
        print("Running")
        """
        Pause current thread for 2 seconds.
        While this thread sleeps:
            - another thread may execute
            - context switching occurs

        sleep() is considered I/O waiting behavior.
        """
        time.sleep(2)
"""
--------------------------------------------------
THREAD CREATION
--------------------------------------------------
Create Thread objects.
target=task
    Means each thread executes task() function.
At this stage:
    - Threads are CREATED
    - Threads are NOT started yet
"""
t1 = threading.Thread(target=task)
t2 = threading.Thread(target=task)
"""
--------------------------------------------------
STARTING THREADS
--------------------------------------------------
start() does NOT directly call the function.
Instead:
    - Creates a separate thread internally
    - Registers it with OS scheduler
    - Begins concurrent execution
Now:
    Main Thread
    Thread-1
    Thread-2
all exist simultaneously.
"""
t1.start()
t2.start()
"""
--------------------------------------------------
JOINING THREADS
--------------------------------------------------
join() blocks the Main Thread until
the specified thread completes execution.
Without join():
    - Main thread may terminate early
    - Program behavior becomes unpredictable
With join():
    - Main thread waits properly
    - Ensures all threads complete before exit
"""
t1.join()
t2.join()
"""
--------------------------------------------------
PROGRAM COMPLETION
--------------------------------------------------
This line executes only after:
    - t1 finishes
    - t2 finishes
Expected total execution time:
    ~10 seconds
Why?
    Both threads sleep simultaneously.
Without threading:
    20 seconds approx.

With threading:
    10 seconds approx.
"""
print("All Threads Completed")
"""
==================================================
INTERNAL EXECUTION FLOW
==================================================
STEP 1:
    Main thread starts program.
STEP 2:
    Thread objects created.
    (No execution yet)
STEP 3:
    t1.start()
        -> OS creates Thread-1
STEP 4:
    t2.start()
        -> OS creates Thread-2
STEP 5:
    Both threads execute task() concurrently.
STEP 6:
    When one thread sleeps:
        -> GIL released
        -> other thread executes
STEP 7:
    join() waits for completion.
STEP 8:
    Program exits safely.
==================================================
GIL (GLOBAL INTERPRETER LOCK)
==================================================
Python allows only ONE thread to execute
Python bytecode at a time.
However:
During blocking operations like:
    - sleep()
    - file I/O
    - network requests
    - DB queries
GIL is temporarily released.
This allows another thread to run.
Therefore:
    Multithreading is useful for:
        -> I/O bound tasks
Not ideal for:
        -> CPU bound tasks
==================================================
WHEN TO USE THREADING
==================================================
GOOD USE CASES:
    - API requests
    - File handling
    - Web scraping
    - Database operations
    - Waiting operations
    - Background tasks
BAD USE CASES:
    - Heavy calculations
    - Image processing
    - Scientific computation
    - Large loops
For CPU intensive work:
    use multiprocessing instead.
==================================================
KEYWORDS SUMMARY
==================================================
Thread
    Smallest unit of execution.
Concurrency
    Multiple tasks progressing together.
Parallelism
    Multiple tasks executing literally together.
start()
    Starts a new thread.
join()
    Waits for thread completion.
sleep()
    Pauses current thread.
GIL
    Allows one Python bytecode execution at a time.
Context Switching
    Switching CPU execution between threads.
I/O Bound
    Waiting-heavy tasks.
CPU Bound
    Calculation-heavy tasks.
==================================================
"""
```
