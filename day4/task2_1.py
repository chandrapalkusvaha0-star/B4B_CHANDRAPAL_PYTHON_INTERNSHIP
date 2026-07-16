call_count = 0 # global

def track_calls():
    global call_count
    call_count += 1
    print("Function called")

for _ in range(4):
    track_calls()

print("Final count:", call_count)