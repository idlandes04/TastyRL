# Source from a shell. All runtime writes stay in the project tree.
export TASTY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
export XDG_CACHE_HOME="$TASTY_ROOT/.local/cache" XDG_CONFIG_HOME="$TASTY_ROOT/.local/config" XDG_DATA_HOME="$TASTY_ROOT/.local/share"
export HF_HOME="$XDG_CACHE_HOME/huggingface" TMPDIR="$TASTY_ROOT/.local/tmp" UV_CACHE_DIR="$XDG_CACHE_HOME/uv"
export TORCH_HOME="$XDG_CACHE_HOME/torch" CUDA_CACHE_PATH="$XDG_CACHE_HOME/cuda" TRITON_CACHE_DIR="$XDG_CACHE_HOME/triton"
export TORCHINDUCTOR_CACHE_DIR="$XDG_CACHE_HOME/inductor" MPLCONFIGDIR="$XDG_CACHE_HOME/matplotlib" NUMBA_CACHE_DIR="$XDG_CACHE_HOME/numba"
export WANDB_MODE=disabled HF_HUB_DISABLE_TELEMETRY=1 VLLM_NO_USAGE_STATS=1 DO_NOT_TRACK=1 PYTHONDONTWRITEBYTECODE=1
export VLLM_CACHE_ROOT="$XDG_CACHE_HOME/vllm" VLLM_CONFIG_ROOT="$XDG_CONFIG_HOME/vllm" RAY_TMPDIR="$TMPDIR"
export NLTK_DATA="$XDG_DATA_HOME/nltk" TOKENIZERS_PARALLELISM=false
mkdir -p "$TMPDIR" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$XDG_DATA_HOME"
# Keep IPC socket names below the Linux sockaddr_un limit using the existing Projects symlink.
export TMPDIR=/home/isaac/Projects/TastyRL/.t
export RAY_TMPDIR="$TMPDIR" VLLM_RPC_BASE_PATH="$TMPDIR"
export LITELLM_LOCAL_MODEL_COST_MAP=True
mkdir -p "$TMPDIR" "$TRITON_CACHE_DIR"
