import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

try:
    from indextts.infer_v2 import IndexTTS2
    print("Successfully imported IndexTTS2")
    
    # Try creating an instance 
    tts = IndexTTS2(model_dir="./checkpoints",
                    cfg_path="./checkpoints/config.yaml",
                    use_fp16=False,
                    use_deepspeed=False,
                    use_cuda_kernel=False)
    print("Successfully created IndexTTS2 instance")
    
except Exception as e:
    print(f"Error testing IndexTTS: {e}")
