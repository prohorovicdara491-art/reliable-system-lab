import datetime

def write_log():
    with open("system.log", "a") as log_file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_file.write(f"System started at {timestamp}\n")

if __name__ == "__main__":
    write_log()
    print("System OK.")