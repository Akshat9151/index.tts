import os
import torch
import platform
import subprocess
import sys

def optimize_environment():
    print("🚀 Optimizing IndexTTS2 environment...")

    # --- THREAD OPTIMIZATION ---
    os.environ["OMP_NUM_THREADS"] = "4"
    os.environ["KMP_BLOCKTIME"] = "1"
    os.environ["KMP_SETTINGS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "4"

    # --- TORCH PERFORMANCE SETTINGS ---
    torch.set_num_threads(4)
    if torch.backends.cudnn.is_available():
        torch.backends.cudnn.benchmark = True
    torch.backends.cuda.matmul.allow_tf32 = True

    # --- DEVICE DETECTION ---
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"🧠 Device detected: {device.upper()}")

    # --- LAUNCH COMMAND (IN SAME PYTHON ENV) ---
    python_exec = sys.executable  # ensures venv310 Python is used

    if device == "cuda":
        print(f"✅ CUDA Version: {torch.version.cuda}")
        print(f"💻 GPU: {torch.cuda.get_device_name(0)}")
        print("⚡ Running FP16 + GPU Optimizations...")
        command = [python_exec, "webui.py", "--fp16", "--cuda_kernel", "--deepspeed"]
    else:
        print("⚙️ Running in CPU fast mode...")
        command = [python_exec, "webui.py", "--fast_cpu"]

    # --- SYSTEM INFO ---
    print(f"🖥️ System: {platform.system()} {platform.release()}")
    print(f"🧩 PyTorch version: {torch.__version__}")
    print(f"🧮 CPU Cores: {os.cpu_count()}")

    print("\n🟢 Launching Index-TTS2 in optimized mode...\n")

    # --- RUN WEBUI ---
    subprocess.run(command)

if __name__ == "__main__":
    optimize_environment()
