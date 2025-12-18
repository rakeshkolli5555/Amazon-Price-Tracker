import requests
from lxml import html
import schedule
import time
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

# --- CONFIGURATION ---
# Replace these with your actual details
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
ASIN_ID = "B0CWPC2W5V"                 # The product ID you want to track

def check_availability(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'Referer': 'https://www.google.com/',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }
    try:
        page = requests.get(url, headers=headers, timeout=10)
        doc = html.fromstring(page.content)
        
        # 1. Get Availability Status
        XPATH_AVAILABILITY = '//div[@id="availability"]//text()'
        raw_availability = doc.xpath(XPATH_AVAILABILITY)
        status = ''.join(raw_availability).split('{')[0].strip() if raw_availability else "Not Found"
        
        # 2. Get Price
        # This XPATH targets the whole number part of the price
        XPATH_PRICE = '//span[@class="a-price-whole"]//text()'
        raw_price = doc.xpath(XPATH_PRICE)
        
        # Clean the price string (remove commas) and convert to integer
        price = 0
        if raw_price:
            price_string = raw_price[0].replace(',', '').replace('.', '')
            price = int(price_string)
            
        return status, price
    except Exception as e:
        print(f"Error scraping: {e}")
        return "Error", 0

def send_email(status, product_id):
    subject = f"AMAZON ALERT: {product_id} is Available!"
    body = f"The product you are tracking is now: {status}\n\nLink: https://www.amazon.in/dp/{product_id}"
    
    # NEW: Properly format the email header and body for UTF-8
    message = f"Subject: {subject}\nContent-Type: text/plain; charset=utf-8\n\n{body}"
    
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            # NEW: Encode the message to utf-8 before sending
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.encode('utf-8'))
        print("✅ Alert email sent successfully!")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

BUY_PRICE = 20000  # Set your budget here (e.g., 15,000 INR)
# --- CONFIGURATION ---
# (Keep your existing email/ASIN settings here)
email_sent = False  # NEW: This acts as a memory for the script

def job():
    global email_sent # Tell Python we want to change the variable above
    
    url = f"https://www.amazon.in/dp/{ASIN_ID}"
    print(f"[{time.strftime('%H:%M:%S')}] Checking: {url}")
    
    status, price = check_availability(url)
    print(f"Status: {status} | Current Price: ₹{price}")
    
    keywords = ['In stock', 'Only', 'Available']
    
    if any(word in status for word in keywords):
        # Only send if the price is right AND we haven't sent an email yet
        if price <= BUY_PRICE and price != 0:
            if not email_sent:
                print("🎯 Price target met! Sending one-time email...")
                clean_message = f"In stock at ₹{price}" 
                send_email(clean_message, ASIN_ID)
                email_sent = True # NEW: This stops future emails
            else:
                print("Item is still in stock, but alert was already sent.")
        else:
            print(f"In stock, but price is above your goal.")

# --- THE START COMMANDS (Crucial) ---
# These lines must be at the very bottom, not indented
print("🚀 Tracker is now running... (Ctrl+C to stop)")
job() # This runs the first check immediately

# This schedules the check to repeat every 5 minutes
schedule.every(5).minutes.do(job)

while True:
    schedule.run_pending()
    time.sleep(1)