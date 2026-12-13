"""HikmahYT visual design tokens."""

# Color palette: layered midnight surfaces with a restrained violet accent.
COLORS = {
    "bg_dark": "#0A0F1C",
    "bg_main": "#0F1728",
    "bg_secondary": "#172238",
    "bg_card": "#141F33",
    "bg_card_hover": "#1B2A42",
    "bg_input": "#101A2D",
    "accent_primary": "#6D5CE8",
    "accent_secondary": "#8172F0",
    "accent_gradient_start": "#6D5CE8",
    "accent_gradient_end": "#4FC3F7",
    "accent_blue": "#1E78AE",
    "accent_green": "#18865F",
    "accent_purple": "#7955C7",
    "accent_orange": "#A6531A",
    "text_primary": "#F4F7FF",
    "text_secondary": "#B2BDD0",
    "text_muted": "#77849B",
    "text_accent": "#A99EFF",
    "success": "#4ADEA8",
    "warning": "#F4B860",
    "error": "#FB7185",
    "info": "#70C7FF",
    "border": "#26344B",
    "border_focus": "#8172F0",
    "progress_bg": "#26344B",
    "progress_fill": "#8172F0",
}

# Font configuration
FONTS = {
    "logo": ("Segoe UI", 27, "bold"),
    "logo_accent": ("Segoe UI", 27, "bold"),
    "heading": ("Segoe UI", 25, "bold"),
    "subheading": ("Segoe UI", 16, "bold"),
    "body": ("Segoe UI", 13),
    "body_bold": ("Segoe UI", 13, "bold"),
    "small": ("Segoe UI", 11),
    "tiny": ("Segoe UI", 10),
    "button": ("Segoe UI", 13, "bold"),
    "tag": ("Segoe UI", 10, "bold"),
}

# Widget dimensions
DIMENSIONS = {
    "window_width": 1180,
    "window_height": 790,
    "min_width": 980,
    "min_height": 680,
    "card_corner": 18,
    "button_corner": 12,
    "input_corner": 14,
    "entry_height": 52,
    "button_height": 46,
    "sidebar_width": 236,
    "thumbnail_width": 320,
    "thumbnail_height": 180,
}

# Animation
ANIMATION = {
    "hover_duration": 150,
    "transition_duration": 300,
}