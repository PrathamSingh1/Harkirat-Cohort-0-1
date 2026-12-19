## Core concepts of an Exchange Market:

1. Current Price -

A price feed which constantly gives you the current price of a stock (the last value at which it was traded)

2. Time series data -

A Database that stores the price of a stock over time.

3. Order Book -

An Order Book is a real-time list of all outstanding buy and sell orders for a particular trading pair (e.g., BTC/USDC) on Backpack Exchange, organized by price and quantity.

4. Order placement UI -

A UI widget that a user can use to place an order

## Types of orders:

There are two types of orders that you place on an exchange.

Market and Limit orders

1. Market order

- I want to buy stocks of TATA for Rs 2000
- I want to buy ETH worth $200
  (market, price, side) is the only input to the API

2. Limit order

- I will buy 1 stock of TATA at Rs 200/stock
  (market, qty, price, side) is the input to the API

## Jargon:

### Markets -

Whenever you trade, you swap one asset for another.
Every pair that you can trade is called a market.

For example -

ETH-USDC

TATA-INR

ETH-BTC (Usualy a combination of two markets, ETH-USDC and BTC-USDC)

### Base asset -

The asset that is being traded (TATA).

### Quote asset -

The asset it is being traded with (INR).

### Orderbook -

A list of currently available limit orders that people have placed. The more the number of orders, the more liquid the exchange is considered.

### Bid -

A limit order of the following type -
I will buy 5 stocks of TATA for Rs 200/stock

### Ask -

A limit order of the following type -
I will sell 5 stocks of TATA for Rs 201/stock

### Market makers -

Big companies that keep the order book liquid (that have a lot of open orders on the orderbook)
