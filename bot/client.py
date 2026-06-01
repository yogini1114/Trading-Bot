import time
import hmac
import hashlib
import requests
from bot.logging_config import setup_logger

BASE_URL = "https://testnet.binancefuture.com"

logger = setup_logger()


class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _sign(self, params):
        query = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _get_timestamp(self):
        return int(time.time() * 1000)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": self._get_timestamp(),
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params = self._sign(params)

        logger.debug(f"Sending order request: {params}")

        try:
            response = self.session.post(url, params=params, timeout=10)
            logger.debug(f"Raw response status: {response.status_code}")
            logger.debug(f"Raw response body: {response.text}")
            response.raise_for_status()
            data = response.json()
            return data

        except requests.exceptions.ConnectionError:
            logger.error("Network error: could not connect to Binance testnet")
            raise ConnectionError("Failed to connect. Check your internet connection.")

        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            raise TimeoutError("Request timed out. Try again.")

        except requests.exceptions.HTTPError as e:
            try:
                err_data = response.json()
                msg = err_data.get("msg", str(e))
                code = err_data.get("code", "unknown")
                logger.error(f"Binance API error {code}: {msg}")
                raise Exception(f"API Error {code}: {msg}")
            except Exception:
                logger.error(f"HTTP error: {e}")
                raise
