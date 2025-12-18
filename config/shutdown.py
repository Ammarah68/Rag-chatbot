import atexit
from typing import Callable, List

# List to hold cleanup functions
_cleanup_functions: List[Callable] = []


def register_cleanup_function(func: Callable):
    """Register a function to be called during shutdown"""
    _cleanup_functions.append(func)


def cleanup_resources():
    """Call all registered cleanup functions"""
    for func in _cleanup_functions:
        try:
            func()
        except Exception as e:
            print(f"Error during cleanup: {e}")


# Register the cleanup function to run at exit
atexit.register(cleanup_resources)


def close_db_connections():
    """Example cleanup function for database connections"""
    print("Closing database connections...")


def clear_temp_files():
    """Example cleanup function for temporary files"""
    print("Clearing temporary files...")