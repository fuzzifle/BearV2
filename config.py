import os


# ==========================
# MODEL SETTINGS
# ==========================

MODEL = "qwen3:8b"

OLLAMA_URL = "http://localhost:11434/api/chat"


# ==========================
# MARS DIRECTORIES
# ==========================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)


STATE_FILE = os.path.join(
    DATA_DIR,
    "state.json"
)


PERSONALITY_FILE = os.path.join(
    DATA_DIR,
    "personality.md"
)


SELF_MODEL_FILE = os.path.join(
    DATA_DIR,
    "self_model.md"
)
# ==========================
# OBSIDIAN MEMORY
# ==========================

OBSIDIAN_VAULT = r"E:\BearV2\Obsidian Vault"

MARS_MEMORY_FOLDER = os.path.join(
    OBSIDIAN_VAULT,
    "AI Memory"
)


BELIEF_FILE = os.path.join(
    MARS_MEMORY_FOLDER,
    "Beliefs.json"
)


KNOWLEDGE_FILE = os.path.join(
    MARS_MEMORY_FOLDER,
    "Knowledge.md"
)

# ==========================
# THINKING SETTINGS
# ==========================

THINK_INTERVAL = 60


MAX_CONTEXT_MESSAGES = 10