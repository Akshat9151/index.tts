"""Configuration class for GPT2."""
from typing import Dict, Any, Iterator, Optional
from dataclasses import dataclass, field, fields, asdict
from transformers.configuration_utils import PretrainedConfig

def camelcase_to_snakecase(key: str) -> str:
    """Convert camelCase to snake_case."""
    import re
    key = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', key)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', key).lower()

@dataclass
class GPT2Config(PretrainedConfig):
    """Configuration class for GPT2 model."""
    model_type: str = "gpt2"
    embd_pdrop: float = 0.1
    resid_pdrop: float = 0.1
    attn_pdrop: float = 0.1
    hidden_dropout_prob: float = 0.1
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name_or_path = kwargs.pop("name_or_path", "gpt2")
        self.architectures = kwargs.pop("architectures", ["GPT2LMHeadModel"])
        self._attn_implementation = "flash_attention_2"  
        self._attn_implementation_internal = None
        self._attn_implementation_autoset = False
    activation_function: str = "gelu_new"
    attn_pdrop: float = 0.1
    bos_token_id: int = 50256
    embd_pdrop: float = 0.1
    eos_token_id: int = 50256
    initializer_range: float = 0.02
    layer_norm_epsilon: float = 1e-5
    n_ctx: int = 1024
    n_embd: int = 768
    n_head: int = 12
    n_inner: Optional[int] = None
    n_layer: int = 12
    n_positions: int = 1024
    reorder_and_upcast_attn: bool = False
    resid_pdrop: float = 0.1
    scale_attn_by_inverse_layer_idx: bool = False
    scale_attn_weights: bool = True
    summary_activation: Optional[str] = None
    summary_first_dropout: float = 0.1
    summary_proj_to_labels: bool = True
    summary_type: str = "cls_index"
    summary_use_proj: bool = True
    torch_dtype: str = "float32"
    transformers_version: str = "4.37.2"
    use_cache: bool = True
    vocab_size: int = 50257

    def __post_init__(self):
        """Post-initialization processing."""
        super().__init__()  # Initialize parent PretrainedConfig
        if self.n_inner is None:
            self.n_inner = 4 * self.n_embd

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary including computed properties."""
        # First get regular fields using dataclasses.asdict()
        d = asdict(self, dict_factory=lambda x: {k: v for (k, v) in x if not k.startswith("_")})
        
        # Convert keys to snake_case
        d = {camelcase_to_snakecase(k): v for k, v in d.items()}
        
        # Add computed properties
        d.update({
            'hidden_size': self.n_embd,
            'max_position_embeddings': self.n_positions,
            'num_attention_heads': self.n_head,
            'num_hidden_layers': self.n_layer,
            'use_return_dict': True,
            'is_encoder_decoder': False,
            'add_cross_attention': False,
            '_name_or_path': self.name_or_path
        })
        return d

    def __getitem__(self, key: str) -> Any:
        """Enable dictionary-style access to attributes."""
        if key.startswith('_'):
            raise KeyError(key)

        # Try direct attribute access first
        if hasattr(self, key):
            return getattr(self, key)

        # Try computed properties
        snake_key = camelcase_to_snakecase(key)
        if snake_key == 'hidden_size':
            return self.n_embd
        elif snake_key == 'max_position_embeddings':
            return self.n_positions
        elif snake_key == 'num_attention_heads':
            return self.n_head
        elif snake_key == 'num_hidden_layers':
            return self.n_layer

        # Finally try dictionary conversion
        d = self.to_dict()
        if snake_key in d:
            return d[snake_key]
        raise KeyError(f"Key '{key}' not found in config")

    def __contains__(self, key: str) -> bool:
        """Check if the configuration has a given attribute."""
        try:
            self[key]
            return True
        except KeyError:
            return False

    def __iter__(self) -> Iterator[str]:
        """Iterate over configuration attributes."""
        config_dict = self.to_dict()
        return iter(config_dict)

    @property
    def hidden_size(self) -> int:
        """Get model hidden size."""
        return self.n_embd

    @property
    def num_attention_heads(self) -> int:
        """Get number of attention heads."""
        return self.n_head

    @property
    def num_hidden_layers(self) -> int:
        """Get number of hidden layers."""
        return self.n_layer

    @property
    def max_position_embeddings(self) -> int:
        """Get maximum position embeddings."""
        return self.n_positions

    @property
    def is_encoder_decoder(self) -> bool:
        """Whether this is an encoder-decoder model."""
        return False

    @property
    def use_return_dict(self) -> bool:
        """Whether to return dictionaries instead of tuples."""
        return True