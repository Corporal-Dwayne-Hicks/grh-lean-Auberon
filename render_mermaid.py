#!/usr/bin/env python3
"""
Render the Mermaid diagram to various formats.
Requires: pip install mermaid-cli (for CLI) or use mermaid.live / GitHub / Obsidian
"""

import subprocess
import sys
from pathlib import Path

MERMAID_FILE = Path(__file__).parent / "proof_construction_map.mmd"

def render_png():
    """Render to PNG using mermaid-cli (mmdc)"""
    try:
        subprocess.run([
            "mmdc", 
            "-i", str(MERMAID_FILE),
            "-o", str(MERMAID_FILE.with_suffix(".png")),
            "-w", "4000",
            "--backgroundColor", "white"
        ], check=True)
        print(f"✅ PNG saved to {MERMAID_FILE.with_suffix('.png')}")
    except FileNotFoundError:
        print("❌ mmdc not found. Install with: npm install -g @mermaid-js/mermaid-cli")
    except subprocess.CalledProcessError as e:
        print(f"❌ Render failed: {e}")

def render_svg():
    """Render to SVG using mermaid-cli"""
    try:
        subprocess.run([
            "mmdc", 
            "-i", str(MERMAID_FILE),
            "-o", str(MERMAID_FILE.with_suffix(".svg")),
            "--backgroundColor", "white"
        ], check=True)
        print(f"✅ SVG saved to {MERMAID_FILE.with_suffix('.svg')}")
    except FileNotFoundError:
        print("❌ mmdc not found. Install with: npm install -g @mermaid-js/mermaid-cli")
    except subprocess.CalledProcessError as e:
        print(f"❌ Render failed: {e}")

def render_pdf():
    """Render to PDF using mermaid-cli"""
    try:
        subprocess.run([
            "mmdc", 
            "-i", str(MERMAID_FILE),
            "-o", str(MERMAID_FILE.with_suffix(".pdf")),
            "--backgroundColor", "white"
        ], check=True)
        print(f"✅ PDF saved to {MERMAID_FILE.with_suffix('.pdf')}")
    except FileNotFoundError:
        print("❌ mmdc not found. Install with: npm install -g @mermaid-js/mermaid-cli")
    except subprocess.CalledProcessError as e:
        print(f"❌ Render failed: {e}")

def view_online():
    """Print URL to view on mermaid.live"""
    import urllib.parse
    with open(MERMAID_FILE) as f:
        content = f.read()
    encoded = urllib.parse.quote(content)
    url = f"https://mermaid.live/edit#pako:{encoded}"
    print(f"🌐 View online: {url}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python render_mermaid.py [png|svg|pdf|online]")
        print("\nOr view directly in:")
        print("  - GitHub/GitLab: just view the .mmd file")
        print("  - VS Code: install 'Markdown Preview Mermaid Support' extension")
        print("  - Obsidian: native support")
        print("  - Notion: native support")
        print("  - mermaid.live: paste the .mmd content")
        return
    
    cmd = sys.argv[1]
    if cmd == "png":
        render_png()
    elif cmd == "svg":
        render_svg()
    elif cmd == "pdf":
        render_pdf()
    elif cmd == "online":
        view_online()
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()