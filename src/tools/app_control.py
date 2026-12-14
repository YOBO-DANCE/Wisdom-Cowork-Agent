# Wisdom CoWork Agent - It can do every task on desktop without u lifting a finger, just tell it what to do and it will do it for you. It can open apps, search the web, and even control your system settings. It's like having a personal assistant that never sleeps!
# Copyright (C) 2026 Tanmay Hathile
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
import shutil
import os
import subprocess
import platform
import shlex
import re
import difflib
from pathlib import Path
from configparser import ConfigParser
from src.core.TTS import Wisdom_cowork_TTS


# Had to keep them here else my posix fellows will have trouble
if platform.system() == "Windows": # I remember people on unix based operating system having problem with this module so I added a if statement for it
    import win32com.client
    from AppOpener import open # Why don't more people make such modules :[

tts = Wisdom_cowork_TTS()
class OpenApps:
    def __init__(self, target_app):
        # Don't really know OOPS hehe
        print(f"Trying to open {target_app}")
        self.target_app = target_app
        self.current_os = platform.system()

    # Windows block starting
    def first_pass(self):
        # Standard subprocess popen so, if a app can be opened from here we don't need to go so deep
        try:
            exec_path = shutil.which(self.target_app)

            if exec_path:
                # This is for those .cmd and .bat app especially developer programs
                if self.current_os == "windows" and exec_path.lower().endswith((".bat", ".cmd")):
                    subprocess.Popen(["cmd.exe", "/c", exec_path])
                    return True

                else:
                    subprocess.Popen([exec_path])
                    return True

            print("Tier 1: could not open with basic module's built-in func(s)")
            return False

        except Exception as e:
            print(f"Tier 1 failed\nError: {e}")

    def second_pass(self):
        # Most apps can be open using AppOpener
        target_lower = self.target_app.lower().strip()

        try:
            open(target_lower, match_closest=False, throw_error=True)
            return True

        except Exception as e:
            print(f"Tier 2 failed\nError: {e}\n")
            return False

    def third_pass(self):
        # This function is for UWP apps
        cmd_app_id = f'powershell -Command "Get-StartApps | Where-Object {{ $_.Name -like \'*{self.target_app}*\' }} | Select-Object -ExpandProperty AppID"'

        
        try:
            app_id = subprocess.run(cmd_app_id, capture_output=True, text=True)

            outputs = [output.strip() for output in app_id.stdout.splitlines() if output.strip()]

            if outputs:
                uwp_matches = [output for output in outputs if output.endswith("!App")]
                chosen_id = uwp_matches[0] if uwp_matches else outputs[0]

                print(f"Opening(tier 3) {self.target_app}")
                subprocess.Popen(f"explorer.exe shell:AppsFolder\\{chosen_id}")
                return True

            else:
                print(f"Tier 3: No UWP matches found for {self.target_app}")
                return False

        except Exception as e:
            print(f"Tier 3 failed\nError: {e}\n")
            return False

    def final_pass(self):
        # The last pass if something is not found here then, the app doesn't exists 
        target_lower = self.target_app.lower().strip()

        try:
            start_menu_paths = [os.path.expandvars(r"%AppData%\Microsoft\Windows\Start Menu\Programs"), os.path.expandvars(r"%ProgramData%\Microsoft\Windows\Start Menu\Programs")]

            for start_menu_path in start_menu_paths:
                for root, dirs, files in os.walk(start_menu_path):
                    for file in files:
                        if file.endswith(".lnk") and target_lower in file.lower():
                            full_path = os.path.join(root, file)

                            shell = win32com.client.Dispatch("WScript.Shell")
                            shortcut = shell.CreateShortcut(full_path)
                            real_target = shortcut.TargetPath

                            subprocess.Popen([real_target])
                            return True

            print(f"Tier 4: No matching shortcuts found for {self.target_app}")
            return False

        except Exception as e:
            print(f"Tier 4 failed\nError: {e}\n")
            return False

    def windows_open_app(self):
        # Edited with AI assistance 
        try:
            if self.first_pass():
                return True, f"Opened {self.target_app}"

            if self.second_pass():
                return True, f"Opened {self.target_app}"

            if self.third_pass():
                return True, f"Opened {self.target_app}"

            if self.final_pass():
                return True, f"Opened {self.target_app}"

            msg = f"No app named {self.target_app} is found!"
            print(msg)
            return False, msg

        except Exception as e:
            msg = f"No app named {self.target_app} is found!\nError: {e}\n"
            print(msg)
            return False, msg
    # Windows Block Ends

    # Linux Block Starts
    def linux_tier_1(self): # the lighting fast shutil.which comes in PLAYYYYY!!!!!!
        exec_path = shutil.which(self.target_app)
        path = os.environ.get("PATH", "")

        if exec_path:
            try:
                subprocess.Popen([exec_path], shell=False)
                return f"Opened {self.target_app}", 1

            except Exception as e:
                print(f"Direct launch failed: {e}")

        # Added this check here because if added at the top, it would fail LOL
        if not path:
            return False

        try:
            executable = {}

            # Splitting TIME!!
            for directory in path.split(os.pathsep):
                if not os.path.isdir(directory):
                    continue

                try:
                    for entry in os.scandir(directory):
                        if entry.is_file() and os.access(entry.path, os.X_OK):
                            # Now lets store it
                            executable[entry.name] = entry.path

                # Tested it once, and I got obliterated with Permission Errors
                except PermissionError:
                    continue

        # Now lets fuzzy strin' em!

            matches = difflib.get_close_matches(self.target_app, executable.keys(), n=1)

            if matches:
                best_match_name = matches[0]
                exec_path = executable[best_match_name]

                subprocess.Popen([exec_path], shell=False)
                return f"Opened {best_match_name}. Please write the app names correctly man, like you wrote {self.target_app} and I fuzzy matched it to {best_match_name})", 1
            
        except Exception as e:
            print(f"Tier 1 failed(Linux Edition)\nError: {e}\n")

        return False

    def linux_tier_2(self):
        Xdg_files_paths = [Path("/usr/share/applications"), Path("~/.local/share/applications").expanduser()]
        files_data = {}

        for paths in Xdg_files_paths:
            if paths.exists():
                # Here I am trying a new way(for me) of fuzzy stringing!
                for file_path in paths.rglob("*.desktop"): # First time using recursive glob, saves so much time LOL
                    try:
                        Config_Read = ConfigParser()
                        Config_Read.read(file_path)

                        if "Desktop Entry" in Config_Read:
                            config_data = Config_Read["Desktop Entry"]

                            app_name = config_data.get("Name", file_path.stem).lower()
                            app_exec_command = config_data.get("Exec", "")

                            files_data[app_name] = app_exec_command

                    # Skipping all the bullshit
                    except:
                        continue

        # Main function starts here
        try:
            target_lower = self.target_app.lower().strip()
            matches = difflib.get_close_matches(target_lower, files_data.keys(), n=1, cutoff=0.6)

            if matches:
                best_match_name = matches[0]
                exec_path = files_data[best_match_name]

                exec_path = os.path.expandvars(exec_path)

                pattern = r"\s+%[a-zA-Z]"

                exec_command = re.sub(pattern, "", exec_path)
                split_exec_command = shlex.split(exec_command)

                if split_exec_command:
                    subprocess.Popen(split_exec_command, shell=False)
                    return True

        except Exception as e:
            print(f"Tier 2 failed\nError: {e}\n")
            return False

    def linux_open(self):
        try:
            try:
                if self.current_os == "Linux":
                    tier_1_success = self.linux_tier_1()

                    if tier_1_success:
                        return

                    tier_2_success = self.linux_tier_2()

                    if tier_2_success:
                        return

            finally:
                pass

        except Exception as e:
            print(f"The app does not exists \n Error: {e}")
    # Linux Block Ends

    # Mac OS Block Starts
    def mac_os_tier_1(self):
        try:
            result = subprocess.run(["open", "-a", self.target_app], capture_output=True, shell=False, text=True)
            return result.returncode == 0

        except Exception as e:
            print(f"Tier 1 failed(Mac OS Edition) \n Error: {e}")
            return False

        # Eazy peazy lemon squeezy

    def mac_os_tier_2(self):
        try:
            Applications_Paths = [Path("/Applications/"), Path("~/Applications/").expanduser()]
            apps_found = {}

            for paths in Applications_Paths:
                if paths.exists():
                    for path in paths.glob("*.app"):
                        app_name = path.stem.lower()

                        # Populating the dictionary
                        apps_found[app_name] = path

            target_lower = self.target_app.lower().strip()
            best_match = None

            if len(target_lower) >= 3:
                substring_matches = [name for name in apps_found.keys() if target_lower in name]
                if substring_matches:
                    best_match = min(substring_matches, key=len)

            if not best_match and len(target_lower) >= 3:
                matches = difflib.get_close_matches(target_lower, apps_found.keys(), n=1, cutoff=0.5)
                if matches:
                    best_match = matches[0]

            if best_match:
                app_path = apps_found[best_match]
                result = subprocess.run(["open", "-a", str(app_path)], shell=False, capture_output=True, text=True)
                return result.returncode == 0

            return False

        except Exception as e:
            print(f"Tier 2 failed (Mac OS Edition) \n Error: {e}")
            return False

    # It worked for me, but I don't know if it will work for you or not, so please test it and let me know if it works or not

    def mac_os_open(self):
        if self.current_os == "Darwin":
            try:
                if self.mac_os_tier_1():
                    return True

                if self.mac_os_tier_2():
                    return True

                print("The app doesn't exist.")
                return False

            except Exception as e:
                print(f"An error occurred while opening the app \n Error: {e}")
                return False


    def open_app(self):
        try:
            if self.current_os == "Windows":
                return self.windows_open_app()

            elif self.current_os == "Darwin":
                return self.mac_os_open()

            elif self.current_os == "Linux":
                return self.linux_open()

            else:
                print(f"Unsupported OS! \n Current OS: {self.current_os}")
                return False

        except Exception as e:
            print(f"Some Error occured: {e}")
            tts.speak("Error occured check the logs.")


def extract_app_name(spoken_text: str) -> str:
    FILLER_WORDS = [
        # Leading / wake / polite phrases
        "hey",
        "hi",
        "okay",
        "ok",
        "please",
        "can you",
        "could you",
        "would you",
        "will you",
        "just",
        "go ahead and",
        "help me",
        "i want to",
        "i need to",
        # Action verbs (open / close / find)
        "open",
        "open up",
        "launch",
        "start",
        "start up",
        "run",
        "load",
        "fire up",
        "boot up",
        "bring up",
        "switch to",
        "pull up",
        "find",  # added "find" so single-clause phrases like "find youtube" strip cleanly
        "look for",  # added "look for" as a common spoken search prefix
        "search for",  # added "search for" as a common spoken search prefix
        "close",
        "quit",
        "exit",
        "kill",
        "stop",
        "shut down",
        # Articles & possessives
        "the",
        "a",
        "an",
        "my",
        "this",
        "that",
        # Trailing filler / generic noun tails
        "now",
        "right now",
        "for me",
        "thanks",
        "thank you",
        "buddy",
        "bro",
        "and",
        "so",
        "app",
        "application",
        "program",
        "software",
        "window",
    ]

    cleaned = " ".join(spoken_text.lower().split()).strip(".,!?")
    fillers_by_length = sorted(set(FILLER_WORDS), key=len, reverse=True)

    changed = True
    while changed and cleaned:
        changed = False
        for phrase in fillers_by_length:
            if cleaned.startswith(phrase + " "):
                cleaned = cleaned[len(phrase) + 1 :].strip()
                changed = True
                break
            if cleaned.endswith(" " + phrase):
                cleaned = cleaned[: -(len(phrase) + 1)].strip()
                changed = True
                break

    print(cleaned)
    return cleaned

if __name__ == "__main__":
    # app_name = input("Enter the name of the app you want to open: ")
    # opener = OpenApps(app_name)
    # opener.open_app()

    app_name = "open spotify and thanks buddy!"
    extract_app_name(app_name)