import time
from pypresence import Presence
import datetime

# Your Discord Application ID
CLIENT_ID = "1444701933867765880"

# RPC Configuration
rpc_config = {
    "details": "His soul lives in the core of dunwall..",
    "state": "Like playing story driven games.",
    "large_image": "https://i.imgur.com/6ESCPpfl.png",  # Fixed the URL
    "large_text": "",
    "small_image": "https://media.tenor.com/k7NfzL8WbQkAAAAi/verified-tag.gif",
    "small_text": "",
    "buttons": [
        {"label": "Guns Lol", "url": "https://guns.lol/spinneret"}
    ]
}

# Custom timestamp from your preset
custom_timestamp = datetime.datetime(2025, 12, 4, 21, 8, 23)
start_time = int(custom_timestamp.timestamp())

def main():
    print("Starting Discord RPC Bot...")
    
    try:
        # Initialize presence
        RPC = Presence(CLIENT_ID)
        RPC.connect()
        print("Connected to Discord!")
        
        # Update presence
        RPC.update(
            details=rpc_config["details"],
            state=rpc_config["state"],
            large_image=rpc_config["large_image"],
            large_text=rpc_config["large_text"],
            small_image=rpc_config["small_image"],
            small_text=rpc_config["small_text"],
            buttons=rpc_config["buttons"],
            start=start_time
        )
        
        print("RPC is now active!")
        print(f"Details: {rpc_config['details']}")
        print(f"State: {rpc_config['state']}")
        print("Bot is running 24/7. Press Ctrl+C to stop.")
        
        # Keep the bot running
        while True:
            time.sleep(15)  # Update every 15 seconds to keep connection alive
            
    except KeyboardInterrupt:
        print("\nShutting down...")
        RPC.close()
    except Exception as e:
        print(f"Error: {e}")
        print("Retrying in 10 seconds...")
        time.sleep(10)
        main()  # Retry connection

if __name__ == "__main__":
    main()
