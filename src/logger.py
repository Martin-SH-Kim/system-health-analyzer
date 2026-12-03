import datetime

def write_log(message):
    timestamp = datetime.datetime.now()

    with open("../logs/system_health.log", "a") as file:
        file.write(str(timestamp) + " " + message + "\n")

