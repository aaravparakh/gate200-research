"""Idea 1 in trials_log.md. Daily, long only.
Buy when the close is 3% above its 200-day average. Sell when it is 3% below."""
from pandas import DataFrame
from freqtrade.strategy import IStrategy


class GateBuffer(IStrategy):
    INTERFACE_VERSION = 3
    timeframe = "1d"
    can_short = False
    startup_candle_count = 250
    minimal_roi = {}
    stoploss = -0.99  # no stop loss, the average is the exit
    process_only_new_candles = True

    window = 200
    buffer = 0.03

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["sma"] = dataframe["close"].rolling(self.window).mean()
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[dataframe["close"] > dataframe["sma"] * (1 + self.buffer), "enter_long"] = 1
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[dataframe["close"] < dataframe["sma"] * (1 - self.buffer), "exit_long"] = 1
        return dataframe
