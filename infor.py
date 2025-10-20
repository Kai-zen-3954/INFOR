import time, datetime

warning = None
while True:
    try:
        now = datetime.datetime.now().hour
        match now:
            case 6:
                warning = "go to hell"
            case 22:
                warning = "you have to sleep"

    except (EOFError, KeyboardInterrupt):
        break
    else:
        if warning:
            print(warning)
            break        
        time.sleep(60)
