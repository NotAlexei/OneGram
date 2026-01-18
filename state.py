import threading

# Verification State Lock
VERIFICATION_STATE = {
    "active": False,
    "user": None,
    "event": threading.Event(),
    "lock": threading.Lock()
}

# Global variable for the proxy link
PROXY_LINK = None
