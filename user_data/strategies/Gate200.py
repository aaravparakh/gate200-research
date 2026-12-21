"""Plain long-only 200-day rule on daily candles, for the fake-money dry-run.
Hold a coin while its daily close is above its 200-day average, otherwise cash.
Run on BTC/USDT and ETH/USDT with max_open_trades 2, so each coin gets about half."""
from pandas import DataFrame
from freqtrade.strategy import IStrategy


class Gate200(IStrategy):
    INTERFACE_VERSION = 3
    timeframe = "1d"
    can_short = False
    startup_candle_count = 250
    minimal_roi = {}
    stoploss = -0.99  # no stop loss, the average is the exit
    process_only_new_candles = True

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["sma200"] = dataframe["close"].rolling(200).mean()
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[dataframe["close"] > dataframe["sma200"], "enter_long"] = 1
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[dataframe["close"] < dataframe["sma200"], "exit_long"] = 1
        return dataframe
