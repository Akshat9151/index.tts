import torch

def check_torch_devices() -> None:
    """
    Quick check for available compute devices and PyTorch configuration.
    Optimized for faster execution.
    """
    print("Checking PyTorch configuration...\n")

    # Check PyTorch version and build
    print(f"PyTorch Version: {torch.__version__}")
    
    # Fast CUDA check without detailed enumeration
    if torch.cuda.is_available():
        print("CUDA is available!")
        print(f"Using CUDA version: {torch.version.cuda}")
        # Get only the first device name for quick check
        try:
            device_name = torch.cuda.get_device_name(0)
            print(f"GPU Device: {device_name}")
        except:
            print("GPU device name not available")
    else:
        print("CUDA is not available - running on CPU")
        # Check for MPS (Apple Metal) support
        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            print("Apple Metal (MPS) acceleration is available!")
        else:
            print("Using CPU only mode")
            # Print CPU info
            import multiprocessing
            print(f"Number of CPU cores: {multiprocessing.cpu_count()}")
    
    # Quick memory check
    if torch.cuda.is_available():
        try:
            print(f"GPU Memory Available: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
        except:
            pass

if __name__ == "__main__":
    check_torch_devices()
