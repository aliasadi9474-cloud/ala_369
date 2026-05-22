"""
Shared constants used throughout the platform.
"""

from enum import Enum
from typing import Dict, List

# ============================================================================
# TIMEFRAMES
# ============================================================================

class TimeFrame(str, Enum):
    """Supported timeframes for market analysis."""
    M1 = "M1"      # 1 minute
    M5 = "M5"      # 5 minutes
    M15 = "M15"    # 15 minutes
    M30 = "M30"    # 30 minutes
    H1 = "H1"      # 1 hour
    H4 = "H4"      # 4 hours
    D1 = "D1"      # 1 day
    W1 = "W1"      # 1 week
    MN1 = "MN1"    # 1 month


TIMEFRAME_TO_MINUTES: Dict[str, int] = {
    "M1": 1,
    "M5": 5,
    "M15": 15,
    "M30": 30,
    "H1": 60,
    "H4": 240,
    "D1": 1440,
    "W1": 10080,
    "MN1": 43200,
}

TIMEFRAME_TO_SECONDS: Dict[str, int] = {
    k: v * 60 for k, v in TIMEFRAME_TO_MINUTES.items()
}

# ============================================================================
# SYMBOLS
# ============================================================================

MAJOR_FOREX_PAIRS: List[str] = [
    "EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "USDCAD", "NZDUSD",
    "EURJPY", "GBPJPY", "EUROGBP", "EURCHF", "AUDNZD", "CADCHF", "CHFJPY"
]

COMMODITY_SYMBOLS: List[str] = [
    "XAUUSD", "XAGUSD", "WTIUSD", "BRENTUSD"
]

CRYPTO_SYMBOLS: List[str] = [
    "BTCUSD", "ETHUSD"
]

INDEX_SYMBOLS: List[str] = [
    "SPX500", "DAX40", "FTSE100", "N225"
]

ALL_SYMBOLS: List[str] = MAJOR_FOREX_PAIRS + COMMODITY_SYMBOLS + CRYPTO_SYMBOLS + INDEX_SYMBOLS

# ============================================================================
# MARKET REGIMES
# ============================================================================

class MarketRegime(str, Enum):
    """Market regime classifications."""
    BULLISH_TREND = "bullish_trend"
    BEARISH_TREND = "bearish_trend"
    RANGING = "ranging"
    HIGH_VOLATILITY = "high_volatility"
    NEWS_SHOCK = "news_shock"
    RECOVERY = "recovery"
    CONSOLIDATION = "consolidation"


REGIME_PROPERTIES: Dict[str, Dict] = {
    MarketRegime.BULLISH_TREND: {"color": "#00AA00", "risk_level": "medium"},
    MarketRegime.BEARISH_TREND: {"color": "#FF0000", "risk_level": "medium"},
    MarketRegime.RANGING: {"color": "#0000FF", "risk_level": "low"},
    MarketRegime.HIGH_VOLATILITY: {"color": "#FF9900", "risk_level": "high"},
    MarketRegime.NEWS_SHOCK: {"color": "#FF00FF", "risk_level": "critical"},
    MarketRegime.RECOVERY: {"color": "#00FFFF", "risk_level": "high"},
    MarketRegime.CONSOLIDATION: {"color": "#999999", "risk_level": "low"},
}

# ============================================================================
# PREDICTION LABELS
# ============================================================================

class PredictionLabel(str, Enum):
    """Prediction output labels."""
    UP = "up"
    DOWN = "down"
    NEUTRAL = "neutral"


class ScenarioLabel(str, Enum):
    """Scenario classification."""
    PRIMARY = "primary"
    ALTERNATIVE = "alternative"
    DEFENSIVE = "defensive"


# ============================================================================
# FEATURE CATEGORIES
# ============================================================================

class FeatureCategory(str, Enum):
    """Categories of features."""
    TECHNICAL = "technical"
    PRICE_ACTION = "price_action"
    TEMPORAL = "temporal"
    NEWS = "news"
    MACRO = "macro"
    EXPERIMENTAL = "experimental"


# ============================================================================
# TECHNICAL INDICATOR PARAMETERS
# ============================================================================

DEFAULT_INDICATOR_PERIODS: Dict[str, int] = {
    "rsi_period": 14,
    "macd_fast": 12,
    "macd_slow": 26,
    "macd_signal": 9,
    "ema_fast": 5,
    "ema_medium": 20,
    "ema_slow": 50,
    "atr_period": 14,
    "adx_period": 14,
    "bollinger_period": 20,
    "bollinger_std_dev": 2,
    "stochastic_period": 14,
    "stochastic_smooth_k": 3,
    "stochastic_smooth_d": 3,
    "ichimoku_conversion": 9,
    "ichimoku_base": 26,
    "ichimoku_displacement": 52,
}

# ============================================================================
# RISK MANAGEMENT
# ============================================================================

DEFAULT_RISK_PERCENT = 0.02  # 2% risk per trade
MAX_POSITION_SIZE = 0.05      # 5% maximum position
MIN_POSITION_SIZE = 0.001     # 0.1% minimum position
DEFAULT_RISK_REWARD_RATIO = 2.0
MAX_DAILY_LOSS_PERCENT = 0.02  # 2% daily loss limit
MAX_TRADES_PER_DAY = 20

PIP_SIZES: Dict[str, float] = {
    "EURUSD": 0.0001,
    "GBPUSD": 0.0001,
    "USDJPY": 0.01,
    "USDCHF": 0.0001,
    "AUDUSD": 0.0001,
    "USDCAD": 0.0001,
    "NZDUSD": 0.0001,
    "XAUUSD": 0.01,
    "XAGUSD": 0.0001,
}

# ============================================================================
# API CONFIGURATION
# ============================================================================

API_TITLE = "Intelligent Market Platform API"
API_VERSION = "1.0.0"
API_DESCRIPTION = "Production-grade market analysis platform with ML predictions"

ALLOWED_ORIGINS: List[str] = [
    "http://localhost:3000",
    "http://localhost:8000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:8000",
]

# ============================================================================
# CACHE SETTINGS (in seconds)
# ============================================================================

CACHE_CANDLE_TTL = 300  # 5 minutes
CACHE_PREDICTION_TTL = 600  # 10 minutes
CACHE_REGIME_TTL = 900  # 15 minutes
CACHE_FEATURE_TTL = 300  # 5 minutes

# ============================================================================
# DATA LIMITS
# ============================================================================

MAX_CANDLES_PER_REQUEST = 10000
MIN_CANDLES_FOR_ANALYSIS = 200
MAX_PREDICTIONS_PER_DAY = 1000

# ============================================================================
# CONFIDENCE THRESHOLDS
# ============================================================================

CONFIDENCE_HIGH = 0.75
CONFIDENCE_MEDIUM = 0.55
CONFIDENCE_LOW = 0.35

# ============================================================================
# BACKTESTING
# ============================================================================

MIN_TRADES_FOR_BACKTEST = 50
MIN_HISTORY_MONTHS = 6
WALK_FORWARD_WINDOW_MONTHS = 3
WALK_FORWARD_STEP_MONTHS = 1

# ============================================================================
# LOGGING
# ============================================================================

LOG_FORMAT = "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# ============================================================================
# PERFORMANCE TARGETS (milliseconds)
# ============================================================================

PERF_TARGET_CANDLE_ANALYSIS = 50
PERF_TARGET_FEATURE_ENGINEERING = 100
PERF_TARGET_PREDICTION = 200
PERF_TARGET_API_RESPONSE = 100
PERF_TARGET_FULL_PIPELINE = 500

# ============================================================================
# FEATURE FLAGS
# ============================================================================

DEFAULT_FEATURE_FLAGS: Dict[str, bool] = {
    "enable_experimental_features": False,
    "enable_news_analysis": True,
    "enable_macro_analysis": True,
    "enable_lstm_model": True,
    "enable_xgboost_model": True,
    "enable_lightgbm_model": True,
    "enable_realtime_updates": True,
    "enable_backtesting": True,
}
