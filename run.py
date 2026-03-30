# =============================================================================
# run.py
# Purpose: Convenience entry point for launching the HELIOS Streamlit app.
#          Instead of typing the full streamlit command every time, just run:
#
#              python run.py
#
#          This script uses subprocess to invoke the Streamlit CLI correctly
#          and ensures the working directory is set to the project root so
#          all relative imports resolve properly.
# =============================================================================

import subprocess
import sys
import os

def main():
    """Launches the HELIOS Streamlit dashboard."""
    print("🛰️  Starting HELIOS – Real-Time Crisis Intelligence System...")
    print("=" * 60)
    print("  Dashboard will open in your browser automatically.")
    print("  Press Ctrl+C to stop the server.")
    print("=" * 60)

    # Ensure we're running from the project root directory
    project_root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_root)

    # Build the Streamlit launch command
    command = [
        sys.executable,          # Use the same Python interpreter that ran this script
        "-m", "streamlit",        # Run streamlit as a module (works across environments)
        "run", "app/main.py",     # Point to our main Streamlit file
        "--server.headless", "false",  # Open browser automatically
        "--theme.base", "dark",        # Use dark theme as our base
    ]

    try:
        subprocess.run(command, check=True)
    except KeyboardInterrupt:
        print("\n\n✅ HELIOS server stopped. Goodbye!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Failed to start HELIOS: {e}")
        print("   Make sure you've installed dependencies: pip install -r requirements.txt")
        sys.exit(1)


if __name__ == "__main__":
    main()
