🚀 Amazon Price & Stock Tracker
A robust Python-based automation tool that monitors Amazon India products for stock availability and price drops. It sends real-time email alerts once your target price is met.

✨ Features
Real-time Monitoring: Checks product status every 5 minutes using the schedule library.

Smart Alerts: Only sends one email per "In Stock" event to avoid inbox spam.

Price Tracking: Extracts live prices and compares them against a user-defined budget.

Bot Protection: Uses custom headers and sessions to bypass automated scraping blocks.

Security Focused: Uses .env files to keep sensitive Gmail credentials safe.

🛠️ Tech Stack
Language: Python 3.x

Libraries: requests, lxml, schedule, python-dotenv.

Communication: SMTP via Gmail.

🚀 Setup Instructions
1. Clone the Repository
Bash

git clone https://github.com/rakeshkolli5555/Amazon-Price-Tracker.git
cd Amazon-Price-Tracker
2. Install Dependencies
Use the requirements.txt file to install all necessary libraries:

Bash

pip install -r requirements.txt
3. Configure Environment Variables
Create a .env file in the root directory and add your credentials:

Plaintext

SENDER_EMAIL=your_email@gmail.com
APP_PASSWORD=your_16_digit_app_password
RECEIVER_EMAIL=target_email@gmail.com
4. Set Your Target
In tracker.py, update the ASIN_ID and BUY_PRICE to match the product you want to track.

🖥️ How it Works (Local Hosting)
The script is designed to run locally on your machine.

Run the script: python tracker.py

The terminal will display live status updates:

[20:15:00] Checking: https://www.amazon.in/dp/B0CWPC2W5V Status: In stock | Current Price: ₹19,899

If the price drops below your goal, an email is sent immediately.

🛡️ Security Note
This project utilizes a .gitignore file to ensure that the .env file (containing your private App Password) is never uploaded to GitHub. Always keep your .env file private.
