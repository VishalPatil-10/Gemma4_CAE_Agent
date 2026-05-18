import subprocess
import os
import time
import pyautogui
import pyperclip

# --- CONFIGURATION PATHS ---
RUNHWX_EXE = r"C:\Program Files\Altair\2026\hwdesktop\hwx\bin\win64\runhwx.exe"
HM_MODEL_PATH = r"C:\Users\Lenovo\Gemma_CAE_Agent\cad_models\beam.hm"
AGENT_SCRIPTS_DIR = "C:/Users/Lenovo/Gemma_CAE_Agent/hm_scripts"


def launch_hm_task(task_name: str):
    """Handles boot sequence for clean HyperMesh session."""
    if task_name == "import_model":
        target_script = os.path.join(AGENT_SCRIPTS_DIR, "import_model.py")
        cmd = [
            RUNHWX_EXE, "-client", "HyperWorksDesktop",
            "-plugin", "HyperworksGeneral", "-profile", "HyperworksGeneral",
            "-l", "en", "-startwith", "HyperMesh",
            "-f", target_script, "-modelfile", HM_MODEL_PATH
        ]
        print(f"\n[JARVIS EXECUTION] Booting HyperMesh 2026 Process Window...")
        subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=os.path.dirname(RUNHWX_EXE))


def dispatch_to_active_hm(task_name: str):
    """Injects execution strings directly into active HyperMesh console viewport via keyboard control."""
    # Complete split mapping table for your interactive presentation layout
    script_map = {
        "apply_material": f"{AGENT_SCRIPTS_DIR}/apply_material.py",
        "apply_constraints": f"{AGENT_SCRIPTS_DIR}/apply_constraints.py",
        "apply_forces": f"{AGENT_SCRIPTS_DIR}/apply_forces.py",
        "create_loadstep": f"{AGENT_SCRIPTS_DIR}/create_loadstep.py",
        "run_solver": f"{AGENT_SCRIPTS_DIR}/run_solver.py",
        "show_results": f"{AGENT_SCRIPTS_DIR}/show_results.py",
    }

    if task_name not in script_map:
        print(f"⚠️ Task {task_name} not recognized in automation mapping matrix.")
        return

    script_to_run = script_map[task_name]

    try:
        # Build standard clean inline execution string
        exec_string = f'exec(open("{script_to_run}", encoding="utf-8").read())'

        print(f"\n[JARVIS EXECUTION] Initializing Injection Interface Array -> {task_name}")
        print("🚨 QUICK! CLICK THE BOTTOM INPUT LINE OF THE HYPERMESH PYTHON WINDOW! 🚨")

        # 3-second terminal countdown for precision control alignment
        for i in range(3, 0, -1):
            print(f"Pasting in {i}...")
            time.sleep(1)

        print("⌨️ Jarvis pasting string block payload...")

        # Load code directly into OS clipboard stream
        pyperclip.copy(exec_string)

        # Deploy OS-level hotkeys to force typing macro execution
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')

    except Exception as e:
        print(f"⚠️ Mechanical Injection Failure: {e}")