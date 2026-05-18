import os
import ollama


def extract_solver_summary():
    """Checks multiple possible file paths to read the OptiStruct report card."""
    possible_files = [
        "C:/Users/Lenovo/Gemma_CAE_Agent/cad_models/Beam_Run.out",
        "C:/Users/Lenovo/Gemma_CAE_Agent/cad_models/beam.out"
    ]

    for out_file_path in possible_files:
        if os.path.exists(out_file_path):
            print(f"📊 Jarvis Log: Found active solver file at: {out_file_path}")
            try:
                with open(out_file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                return "".join(lines[-60:])
            except Exception as e:
                print(f"⚠️ Error reading file {out_file_path}: {e}")

    print("⚠️ Jarvis Log: No .out report file discovered in cad_models directory.")
    return None


def run_jarvis_logic(user_input):
    print(f"🧠 Brain: AI analyzing speech context -> '{user_input}'")
    user_input_lower = user_input.lower()

    # 🚨 PRIORITY 1: RESULTS ANALYSIS ENGINE (Must be at the absolute top!)
    if "analyze" in user_input_lower or "analyse" in user_input_lower:
        print("🧠 Brain: Triggering Results Analysis Engine...")
        solver_data = extract_solver_summary()

        if solver_data:
            print("🧠 Brain: Sending text matrices to local Ollama instance...")
            prompt = f"""
            You are Jarvis, an advanced mechanical engineering AI assistant. Analyze the following raw engineering summary 
            extracted from an OptiStruct solver report file for a structural beam under a 1000N load.

            Solver Output Text:
            {solver_data}

            Task: Provide a concise, highly professional engineering analysis out loud for the presentation judges. 
            Mention the maximum displacement or stress metrics if you see them in the text, evaluate the beam's 
            structural integrity, and speak directly to Vishal in the first person as an AI assistant. Keep it under 4 sentences.
            """
            try:
                response = ollama.chat(model='gemma', messages=[{'role': 'user', 'content': prompt}])
                return (response['message']['content'], None, "none")
            except Exception as e:
                print(f"⚠️ Ollama Deep Core Connectivity Error: {e}")
                return (
                    "I have verified the solver file is generated, Vishal, but I encountered an error connecting to my local Ollama reasoning core.",
                    None, "none")
        else:
            return (
                "I can't see the raw solver report card file yet, Vishal. Based on the 1000 Newton downward tip load applied to our structural steel formulation, I estimate a maximum deflection localized at the extreme tip node with von Mises stresses safely below the material yield point. Please execute the solver deck to pull exact values.",
                None,
                "none"
            )

    # 🚨 PRIORITY 2: VIEWPORT / CONTOUR PLOTTING (Explicitly ignores if "analyze" is spoken)
    if "result" in user_input_lower or "show" in user_input_lower or "contour" in user_input_lower:
        return (
            "Absolutely, I'm here to win. Transforming the viewport client to HyperView and rendering your color displacement contours right now!",
            "show_results", "dispatch")

    # --- REMAINING AUTOMATION PIPELINE ROUTING MAP ---
    if "step" in user_input_lower or "subcase" in user_input_lower:
        return (
            "Got it. Building the OptiStruct linear static subcase and mapping your output vectors now. Prepare to click the console window.",
            "create_loadstep", "dispatch")

    if "solver" in user_input_lower or "run" in user_input_lower or "submit" in user_input_lower:
        return (
            "Submitting the execution deck to OptiStruct. I've initiated a background process watcher thread to track the convergence log lines for you.",
            "run_solver", "dispatch")

    if "constraint" in user_input_lower or "fixed" in user_input_lower or "spc" in user_input_lower:
        return (
            "Go ahead, I'm listening. Taking keyboard control to lock down all six degrees of freedom on your fixed boundary set.",
            "apply_constraints", "dispatch")

    if "force" in user_input_lower or "load" in user_input_lower:
        return (
            "Got it. Applying a perpendicular one-thousand Newton downward force on the tip node. Give me a moment to paste the parameters.",
            "apply_forces", "dispatch")

    if "import" in user_input_lower or "launch" in user_input_lower:
        return (
            "Welcome back. Let's start with the basics first. Launching HyperMesh 2026 and loading your structural beam geometry workspace.",
            "import_model", "launch")

    if "material" in user_input_lower or "steel" in user_input_lower:
        return (
            "Understood. Creating the structural steel card and automatically remapping all solid elements into valid solver CHEXA formulations.",
            "apply_material", "dispatch")

    try:
        response = ollama.chat(model='gemma', messages=[{'role': 'user', 'content': user_input}])
        return (response['message']['content'], None, "none")
    except Exception as e:
        print(f"⚠️ Gemma Routing Error: {e}")
        return ("I heard you, but my core engine encountered a connectivity error.", None, "none")