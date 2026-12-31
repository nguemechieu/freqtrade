from enum import StrEnum


class CandleType(StrEnum):
    """Enum to distinguish candle types"""

    SPOT = "spot"
    FUTURES = "futures"
    MARK = "mark"
    INDEX = "index"
    PREMIUMINDEX = "premiumIndex"

    # TODO: Could take up less memory if these weren't a CandleType
    FUNDING_RATE = "funding_rate"
    OPEN_INTEREST = "open_interest"
    # BORROW_RATE = "borrow_rate"  # * unimplemented

    def __str__(self) -> str:
        # Preserve the historical on-disk and display spelling.
        return self.name.lower()

    @staticmethod
    def from_string(value: str) -> "CandleType":
        if not value:
            # Default to spot
            return CandleType.SPOT
        if value == "premiumindex":
            return CandleType.PREMIUMINDEX
        return CandleType(value)

    @staticmethod
    def get_default(trading_mode: str) -> "CandleType":
        if trading_mode == "futures":
            return CandleType.FUTURES
        return CandleType.SPOT
