# Telegram 1-Click Vulnerability PoC

This tool demonstrates a proof-of-concept for IP exposure via Telegram proxies.

## Setup Guide

### Prerequisites
*   Python 3.x installed on your system.

### Installation

1.  Clone or download this repository.
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Configuration

1.  Open `config.py` in a text editor.
2.  Update the following values:
    *   `BOT_TOKEN`: Your Telegram Bot Token (from @BotFather).
    *   `LOG_CHANNEL`: The Channel ID where logs will be sent.
    *   `ADMIN_USERNAME`: Your Telegram username (for admin checks).



### Usage

1.  Run the main script:
    ```bash
    python3 main.py
    ```
    *   Optionally, specify a port: `python3 main.py 9090`

2.  The script will start a server and display a `tg://proxy` link.
3.  Share this link. When a user clicks it and connects, their IP and info will be logged.

### Logs
*   Victims are logged to the console and saved to `victims.txt`.
*   Verified users (via the bot) are sent to the configured Telegram channel.

### Admin Commands

The bot includes an admin panel for broadcasting messages to all captured victims.

1.  **Access Admin Panel**:
    *   Start a chat with your bot.
    *   Send the command `/start`.
    *   If your username matches `ADMIN_USERNAME` in `config.py`, you will see an "Admin Panel 🔴" button.

2.  **Broadcast Message**:
    *   Click "Admin Panel 🔴".
    *   Click "📢 Send Message (Broadcast)".
    *   This will send a message to all users who have previously interacted with the bot/proxy.

3.  **Changing the Broadcast Message**:
    *   The default message is "Hi from @NotAlexei".
    *   To change this, open `bot.py`.
    *   Find the `broadcast_message` function (around line 54).
    *   Edit the `msg` variable to your desired text.
