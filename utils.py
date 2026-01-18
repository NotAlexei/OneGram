import requests

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def get_ip():
    try:
        # Force IPv4 using ipify
        response = requests.get("https://api.ipify.org", timeout=5)
        return response.text.strip() or "127.0.0.1"
    except:
        return "127.0.0.1"

def get_ip_info(ip):
    try:
        # Free API, no key required. HTTP only.
        # Added lat,lon for maps, and hosting for detection
        url = f"http://ip-api.com/json/{ip}?fields=status,country,city,isp,org,mobile,proxy,hosting,lat,lon"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "success":
                return data
    except Exception:
        pass
    return None

def generate_maps_link(lat, lon):
    return f"https://www.google.com/maps?q={lat},{lon}"

def fingerprint_client(data):
    """
    Heuristic fingerprinting based on initial packet size/pattern.
    This is NOT 100% accurate as MTProto is encrypted and padded.
    """
    size = len(data)
    
    if size == 0:
        return "Unknown"
        
    if size < 64:
        return "Likely Mobile (Android/iOS) or Minimal Handshake"
    elif 64 <= size < 128:
        return "Likely Desktop (Windows/Mac/Linux)"
    elif size >= 128:
        return "Unknown (Large Packet - possibly padded)"
    
    return "Unknown"

def parse_proxy_protocol(data):
    if data.startswith(b"PROXY TCP4 ") or data.startswith(b"PROXY TCP6 "):
        lines = data.split(b"\r\n")
        proxy_line = lines[0].decode()
        parts = proxy_line.split()
        if len(parts) >= 6:
            return parts[2]

    if data.startswith(b"\r\n\r\n\x0d\r\nQUIT\n"):
        if len(data) > 16:
            pass

    return None

def is_telegram_server(ip_data):
    """
    Checks if the IP is a hosting/datacenter IP using ip-api data.
    """
    if not ip_data:
        return False
    
    # Check the explicit 'hosting' boolean if available
    if ip_data.get("hosting") is True:
        return True
        
    # Fallback: Check if the ISP or Org indicates hosting/datacenter
    isp = ip_data.get("isp", "").lower()
    org = ip_data.get("org", "").lower()
    
    # Common datacenter keywords
    hosting_keywords = [
        "datacenter", "hosting", "server", "cloud", "network", 
        "digitalocean", "aws", "amazon", "google", "microsoft", "azure",
        "hetzner", "ovh", "leaseweb", "linode", "vultr", "gcore"
    ]
    
    for keyword in hosting_keywords:
        if keyword in isp or keyword in org:
            return True
            
    return False
