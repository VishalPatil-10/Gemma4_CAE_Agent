import tkinter as tk
import speech_recognition as sr
import pyttsx3
import sys
import threading
import queue
import time
import ctypes  # 🚨 Native Windows COM hook to prevent background thread audio freezes
from agent import run_jarvis_logic
from tools import launch_hm_task, dispatch_to_active_hm

# Thread-safe communication queue from background loop to Tkinter GUI
ui_queue = queue.Queue()


def update_hud_status(status_text, command_text=None):
    """Pushes status updates into the queue for the UI thread to display."""
    ui_queue.put({"status": status_text, "command": command_text})


def speak(text: str):
    """Outputs text to the console, updates HUD, and speaks via TTS engine."""
    print(f"🤖 Jarvis: {text}")
    update_hud_status("🔊 SPEAKING...", text)
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if voices:
            engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 180)
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
        del engine
    except Exception as e:
        print(f"⚠️ Audio Playback Warning: {e}")


def voice_assistant_backend_loop():
    """Background thread function that runs the mic listener and agent routing logic."""
    # 🚨 THE FIX: Initialize Windows COM engine for this background thread immediately
    try:
        ctypes.windll.ole32.CoInitialize(None)
    except:
        pass

    # Allow the UI window to settle on screen before speaking initialization strings
    time.sleep(1.5)
    speak("Gemma Cloud Engineering Core initialized. All systems nominal.")
    speak("How can I help you today, Vishal?")

    r = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            update_hud_status("⚡ TUNING MIC...")
            r.adjust_for_ambient_noise(source, duration=0.5)

            update_hud_status("🎙️ LISTENING...")
            try:
                audio = r.listen(source, timeout=None, phrase_time_limit=7)
                update_hud_status("⏳ THINKING...")

                user_input = r.recognize_google(audio)
                print(f"👤 You: {user_input}")
                update_hud_status("🧠 ROUTING...", f'"{user_input}"')

                user_input_lower = user_input.lower()

                if "exit" in user_input_lower or "shutdown" in user_input_lower or "goodbye" in user_input_lower:
                    speak("Freezing operational automation arrays. Exiting clean. Goodbye!")
                    ui_queue.put("QUIT")
                    break

                # Process logic through our agent layer
                response_text, task_name, action_type = run_jarvis_logic(user_input)

                # 1. Speak the confirmation out loud
                if response_text:
                    speak(response_text)

                # 2. Trigger the targeted keyboard injections or launch scripts
                if action_type == "launch":
                    update_hud_status("🚀 LAUNCHING...", f"Task: {task_name}")
                    launch_hm_task(task_name)
                elif action_type == "dispatch":
                    update_hud_status("💉 INJECTING...", f"Running: {task_name}.py")
                    dispatch_to_active_hm(task_name)

            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue  # Silent ignore for ambient noise jumps
            except Exception as e:
                print(f"🧠 System Loop Exception: {e}")
                update_hud_status("⚠️ ERROR ENCOUNTERED")
                time.sleep(1)


class JarvisHUD:
    """Creates a transparent, borderless heads-up display overlay that stays on top of HyperMesh."""

    def __init__(self, root):
        self.root = root
        self.root.title("Jarvis CAE HUD")

        # Window Dimensions and position (Top Right area of screen)
        window_width = 380
        window_height = 100
        screen_width = self.root.winfo_screenwidth()
        self.root.geometry(f"{window_width}x{window_height}+{screen_width - window_width - 40}+50")

        # 🚨 STYLING THE HUD: Borderless, Translucent, and Always-On-Top
        self.root.overrideredirect(True)  # Removes title bar window decorations
        self.root.attributes("-topmost", True)  # Forces overlay position over HyperMesh
        self.root.attributes("-alpha", 0.85)  # 85% opacity transparency effect
        self.root.configure(bg="#0b0f19")  # Deep tech dark space blue background

        # Drag-and-Drop functionality binding so you can move it on screen manually
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.drag_window)

        # Decorative high-tech cyan indicator side-accent strip
        accent_bar = tk.Frame(self.root, bg="#00f0ff", width=4)
        accent_bar.pack(side="left", fill="y")

        # Container for textual output arrays
        text_frame = tk.Frame(self.root, bg="#0b0f19")
        text_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)

        # System Status Display Label (Listening, Thinking, Injecting, etc.)
        self.status_label = tk.Label(
            text_frame, text="⚡ SYSTEM BOOTING",
            font=("Segoe UI", 11, "bold"), fg="#00f0ff", bg="#0b0f19", anchor="w"
        )
        self.status_label.pack(fill="x")

        # Subtext Display Label showing raw detected voice sentences or current file scripts
        self.command_label = tk.Label(
            text_frame, text="Connecting to Gemma framework arrays...",
            font=("Segoe UI", 9, "italic"), fg="#8a95a5", bg="#0b0f19", anchor="w", justify="left"
        )
        self.command_label.pack(fill="x", pady=4)

        # Start looking for updates from the background thread queue loop
        self.root.after(100, self.poll_queue_updates)

    def start_drag(self, event):
        self._drag_x = event.x
        self._drag_y = event.y

    def drag_window(self, event):
        x = self.root.winfo_x() - self._drag_x + event.x
        y = self.root.winfo_y() - self._drag_y + event.y
        self.root.geometry(f"+{x}+{y}")

    def poll_queue_updates(self):
        """Checks the multi-threaded safe message queue for layout display refreshes."""
        try:
            while True:
                msg = ui_queue.get_nowait()
                if msg == "QUIT":
                    self.root.destroy()
                    sys.exit(0)

                # Update text inside interface layouts safely
                self.status_label.config(text=msg["status"])
                if msg["command"] is not None:
                    # Clip length slightly if words overflow bounding dimensions
                    display_text = msg["command"]
                    if len(display_text) > 48:
                        display_text = display_text[:45] + "..."
                    self.command_label.config(text=display_text, fg="#8a95a5")
                else:
                    self.command_label.config(text="System waiting for voice cue input.", fg="#4b5563")

                ui_queue.task_done()
        except queue.Empty:
            pass

        # Keep polling every 100 milliseconds
        self.root.after(100, self.poll_queue_updates)


if __name__ == "__main__":
    # Create the root Tkinter application window context
    root = tk.Tk()
    hud = JarvisHUD(root)

    # Launch background thread daemon processing loops
    backend_thread = threading.Thread(target=voice_assistant_backend_loop)
    backend_thread.daemon = True
    backend_thread.start()

    # Execute primary desktop rendering loop
    root.mainloop()