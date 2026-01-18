def load_victims_info():
    victims = {}
    try:
        with open("victims.txt", "r") as f:
            for line in f:
                # Simple parsing strategy
                parts = line.strip().split(" ")
                data = {}
                for part in parts:
                    if ":" in part:
                        k, v = part.split(":", 1)
                        data[k] = v
                
                if "ID" in data:
                    uid = data["ID"]
                    if uid not in victims:
                        victims[uid] = {"name": "Unknown", "ip": "Logged", "username": "Unknown", "is_mobile": False}
                    
                    # Update with best available info
                    if "NAME" in data: victims[uid]["name"] = data["NAME"].replace("_", " ") 
                    if "USERNAME" in data: victims[uid]["username"] = data["USERNAME"]
                    
                    # IP Priority Logic:
                    # 1. If we don't have an IP, take this one.
                    # 2. If the current stored IP is NOT mobile, and this new one IS mobile, take the new one.
                    # 3. Otherwise, keep the existing one (prefer first capture or existing mobile).
                    
                    new_ip = data.get("IP")
                    new_is_mobile = data.get("MOBILE") == "Yes"
                    
                    if new_ip:
                        current_ip = victims[uid].get("ip")
                        current_is_mobile = victims[uid].get("is_mobile")
                        
                        if current_ip in ["Logged", "Unknown"]:
                            victims[uid]["ip"] = new_ip
                            victims[uid]["is_mobile"] = new_is_mobile
                        elif new_is_mobile and not current_is_mobile:
                            # Upgrade to Mobile IP
                            victims[uid]["ip"] = new_ip
                            victims[uid]["is_mobile"] = new_is_mobile
                            
    except Exception:
        pass
    return victims

def write_victims(ip, port, timestamp, verified_user=None, is_mobile=False):
    with open("victims.txt", "a") as f:
        mobile_str = "Yes" if is_mobile else "No"
        if verified_user:
            # Replace spaces in name with underscores for simple parsing later if needed
            safe_name = verified_user['name'].replace(" ", "_")
            f.write(f"VERIFIED_USER USERNAME:{verified_user['username']} ID:{verified_user['id']} NAME:{safe_name} LANG:{verified_user['lang']} PREMIUM:{verified_user['premium']} IP:{ip} MOBILE:{mobile_str} TIME:{timestamp}\n")
        else:
            f.write(f"IP:{ip} PORT:{port} MOBILE:{mobile_str} TIME:{timestamp}\n")
        f.write("-" * 50 + "\n")


