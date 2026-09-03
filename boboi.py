"""
Backward compatibility launcher for boboi-or-sleep.

Redirects execution to the new modular main application.
"""

from main import main

if __name__ == "__main__":
    main()