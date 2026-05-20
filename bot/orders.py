from bot.client import client
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        logger.info(
            f"Order Request => Symbol: {symbol}, Side: {side}, Type: {order_type}, Quantity: {quantity}, Price: {price}"
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        # LIMIT order needs price + timeInForce
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logger.info(f"Order Response => {response}")

        return response

    except Exception as e:

        logger.error(f"Order Failed => {str(e)}")

        raise