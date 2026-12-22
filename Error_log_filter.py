# The server's log, one text per event: time, log level, message.
# The tests also try other values here, so keep log_lines at the top.
log_lines = [
    "09:15:02 INFO Server started",
    "09:15:47 ERROR Disk full on /data",
    "09:16:40 WARNING Retry after ERROR in job 7",
    "09:17:05 ERROR Connection lost to db-01",
    "09:18:30 INFO Backup finished",
]

# Your code below: fix the colleague's code, so errors holds the time and the message of each error.
errors = []
for line in log_lines:
    time, level, message = line.split(" ", 2)
    if level == "ERROR":
       errors.append(f"{time} {message}")
       print(errors)
       print(f"{time} {message}")
