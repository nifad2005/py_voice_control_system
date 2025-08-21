import speech_recognition as sr
import pyautogui
import time
import os
import subprocess
import webbrowser

# --- 1. Function to listen for voice commands ---
def listen_for_command(prompt="Give a command..."):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print(prompt)
        r.pause_threshold = 0.8
        try:
            audio = r.listen(source, timeout=5)
            print("Processing...")
            command = r.recognize_google(audio, language='en-US').lower()
            print(f"You said: '{command}'")
            return command
        except sr.UnknownValueError:
            print("Could not understand the audio. Please try again.")
            return ""
        except sr.RequestError as e:
            print(f"Request error; {e}")
            return ""
        except sr.WaitTimeoutError:
            print("Timeout, no command heard.")
            return ""

# --- 2. Function to execute commands ---
def execute_command(command):
    # Mouse commands
    # The 'right click' check should be before 'left click'
    if "right click" in command:
        print("Performing right click...")
        pyautogui.rightClick()
    elif "left click" in command or "click" in command:
        print("Performing left click...")
        pyautogui.click()
    elif "double click" in command:
        print("Performing double click...")
        pyautogui.doubleClick()
    elif "scroll up" in command:
        print("Scrolling up...")
        pyautogui.scroll(500)
    elif "scroll down" in command:
        print("Scrolling down...")
        pyautogui.scroll(-500)

    # Simplified mouse movement
    elif "move up" in command:
        print("Moving mouse up...")
        pyautogui.move(0, -50)
    elif "move down" in command:
        print("Moving mouse down...")
        pyautogui.move(0, 50)
    elif "move left" in command:
        print("Moving mouse left...")
        pyautogui.move(-50, 0)
    elif "move right" in command:
        print("Moving mouse right...")
        pyautogui.move(50, 0)

    # Absolute mouse movement
    elif "move to" in command:
        parts = command.split()
        try:
            x_coord_str = parts[parts.index("to") + 1]
            y_coord_str = parts[parts.index("to") + 2]
            
            x_coord = int(''.join(filter(str.isdigit, x_coord_str)))
            y_coord = int(''.join(filter(str.isdigit, y_coord_str)))

            pyautogui.moveTo(x_coord, y_coord, duration=1)
            print(f"Moving mouse to ({x_coord}, {y_coord})")
        except (ValueError, IndexError):
            print("Invalid 'move to' command. Please use 'move to X Y'.")

    # Keyboard and system commands
    elif "type" in command:
        print("Ready to type. Please say what you want to write...")
        time.sleep(1)
        text_to_type = listen_for_command(prompt="Say what you want to type...")
        if text_to_type:
            pyautogui.write(text_to_type)
            print(f"Typed: '{text_to_type}'")
    elif "press enter" in command:
        print("Pressing Enter...")
        pyautogui.press('enter')
    elif "press backspace" in command:
        print("Pressing Backspace...")
        pyautogui.press('backspace')
    elif "press space" in command:
        print("Pressing Space...")
        pyautogui.press('space')
    elif "go to" in command:
        url = command.replace("go to", "").strip()
        print(f"Opening website: {url}...")
        webbrowser.open(f"http://{url}")
    elif "new tab" in command:
        print("Opening new tab...")
        pyautogui.hotkey('ctrl', 't')
    elif "close tab" in command:
        print("Closing current tab...")
        pyautogui.hotkey('ctrl', 'w')
    elif "open" in command:
        app_name = command.replace("open", "").strip().lower()
        print(f"Attempting to open {app_name}...")
        try:
            subprocess.Popen(app_name, shell=True)
            print(f"Opened {app_name}")
        except FileNotFoundError:
            print(f"Could not find application: {app_name}")
        except Exception as e:
            print(f"An error occurred: {e}")
    elif "close window" in command:
        print("Closing active window...")
        pyautogui.hotkey('alt', 'f4')
    else:
        print("Unknown command. No action taken.")

# --- 3. Main program loop ---
def main():
    print("Voice-controlled mouse and keyboard application started. Say 'stop' to exit.")
    try:
        while True:
            command = listen_for_command()
            if command:
                if "stop" in command:
                    print("Exiting program.")
                    break
                execute_command(command)
    except KeyboardInterrupt:
        print("\nProgram manually exited.")

if __name__ == "__main__":
    main()
