import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
MODELS_DIR = os.path.join(BASE_DIR, "models")

# New Premium Light Theme (Royal Blue & Indigo)
COLORS = {
    "background": "#F6F8FC",
    "cards": "#FFFFFF",
    "sidebar": "#FFFFFF",
    "borders": "rgba(0, 0, 0, 0.08)",
    "primary": "#4169E1",      # Royal Blue
    "primary_hover": "#3154C4",
    "secondary": "#4B0082",    # Indigo
    "success": "#10B981",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "text": "#1E293B",         # Dark Charcoal
    "muted_text": "#64748B"
}
