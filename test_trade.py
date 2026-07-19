from py_clob_client.client import ClobClient
from dotenv import load_dotenv
from py_clob_client.clob_types import OrderArgs, OrderType
from py_clob_client.order_builder.constants import BUY
import os

load_dotenv()  # Load environment variables from .env file

host = "https://clob.polymarket.com"
chain_id = 137  # Polygon mainnet
private_key = os.getenv("PRIVATE_KEY")

client = ClobClient(host, key=private_key, chain_id=chain_id)

# Get existing API key, or create one if none exists
user_api_creds = client.create_or_derive_api_creds()

print("API Key:", user_api_creds.api_key)
print("Secret:", user_api_creds.api_secret)
print("Passphrase:", user_api_creds.api_passphrase)


signature_type = 2 # browser wallet
funder_address =  os.getenv("POLYMARKET_ADDRESS")

client = ClobClient(
    host,
    key=private_key,
    chain_id=chain_id,
    creds=user_api_creds,
    signature_type=signature_type,
    funder=funder_address
)

print("Successfully reinitialized Polymarket CLOB!")

# Get market info first
market = client.get_market("0x21635342800f1584a9704b3ea33ab7d72888f4d456d8c0d47dc4f5b7ac567869") # find this in the market info

response = client.create_and_post_order(
    OrderArgs(
        token_id="66150335518973485281208522035261862965639900304715218501754568018188026407310", # find this in market info
        price=0.50,       # Price per share ($0.50)
        size=2,          # Number of shares
        side=BUY,         # BUY or SELL
    ),
)

print("Order ID:", response["orderID"])
print("Status:", response["status"])
