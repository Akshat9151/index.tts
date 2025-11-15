import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from indextts.gpt.config import GPT2Config

def test_gpt2_config():
    # Create a config instance
    config = GPT2Config()
    
    print("Testing GPT2Config functionality...")
    
    # Test iteration
    print("\n1. Testing iteration:")
    for key in config:
        if key.startswith("_"):  # Skip internal attributes
            continue
        print(f"  Found config key: {key}")
    
    # Test dictionary-style access
    print("\n2. Testing dictionary-style access:")
    print(f"  vocab_size = {config['vocab_size']}")
    print(f"  n_layer = {config['n_layer']}")
    print(f"  n_head = {config['n_head']}")
    
    # Test length
    print("\n3. Testing length:")
    print(f"  Config has {len(config)} attributes")
    
    # Test to_dict conversion
    print("\n4. Testing to_dict:")
    config_dict = config.to_dict()
    print(f"  Successfully converted to dict with {len(config_dict)} items")
    
    # Test properties
    print("\n5. Testing properties:")
    print(f"  num_attention_heads: {config.num_attention_heads}")
    print(f"  num_hidden_layers: {config.num_hidden_layers}")
    print(f"  hidden_size: {config.hidden_size}")
    print(f"  max_position_embeddings: {config.max_position_embeddings}")
    
    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_gpt2_config()