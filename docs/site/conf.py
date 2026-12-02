project = "takt"
author = "Valentin Ackva, Fares Schulz and Lina Campanella"
copyright = "2026, " + author

extensions = ["myst_parser"]
myst_enable_extensions = ["colon_fence"]
source_suffix = {".md": "markdown"}
exclude_patterns = ["_build"]

html_title = "takt"
html_theme = "shibuya"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_theme_options = {
    "github_url": "https://github.com/anira-project/takt",
    "accent_color": "violet",
    "nav_links": [
        {"title": "Design", "url": "design"},
        {"title": "Quality", "url": "quality"},
        {"title": "anira", "url": "https://anira-project.github.io/anira/"},
    ],
}
