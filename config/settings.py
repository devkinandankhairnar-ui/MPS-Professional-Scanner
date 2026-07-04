from pathlib import Path

# ==================================================
# Project Paths
# ==================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

# --------------------------------------------------
# Data
# --------------------------------------------------

DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
WEEKLY_DATA_DIR = DATA_DIR / "weekly"
MARKET_DATA_DIR = DATA_DIR / "market"

# --------------------------------------------------
# Universe
# --------------------------------------------------

UNIVERSE_DIR = ROOT_DIR / "universe"
UNIVERSE_FILE = UNIVERSE_DIR / "nifty500.csv"

# --------------------------------------------------
# Database
# --------------------------------------------------

DATABASE_DIR = ROOT_DIR / "database"

# --------------------------------------------------
# Reports / Logs
# --------------------------------------------------

REPORT_DIR = ROOT_DIR / "reports"
LOG_DIR = ROOT_DIR / "logs"

# ==================================================
# Create Required Folders
# ==================================================

DATA_DIR.mkdir(parents=True, exist_ok=True)

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

WEEKLY_DATA_DIR.mkdir(parents=True, exist_ok=True)

MARKET_DATA_DIR.mkdir(parents=True, exist_ok=True)

UNIVERSE_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

REPORT_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR.mkdir(parents=True, exist_ok=True)

# ==================================================
# Yahoo Finance
# ==================================================

PERIOD = "2y"

INTERVAL = "1d"

AUTO_ADJUST = True

DOWNLOAD_THREADS = 8

DOWNLOAD_RETRY = 3

DOWNLOAD_SLEEP = 1

DATABASE_FORMAT = "parquet"

# ==================================================
# Moving Averages
# ==================================================

SMA_SHORT = 50

SMA_MEDIUM = 150

SMA_LONG = 200

EMA_SHORT = 21

# ==================================================
# Trend Template
# ==================================================

LOOKBACK_52W = 252

MA200_TREND_DAYS = 20

ABOVE_LOW_PERCENT = 25

BELOW_HIGH_PERCENT = 25

# ==================================================
# Relative Strength
# ==================================================

RETURN_3M_DAYS = 63

RETURN_6M_DAYS = 126

RETURN_12M_DAYS = 252

# ==================================================
# ADR / ATR
# ==================================================

ADR_PERIOD = 20

ATR_PERIOD = 14

# ==================================================
# Pivot
# ==================================================

PIVOT_LOOKBACK = 30

# ==================================================
# Volume
# ==================================================

VOLUME_AVG_SHORT = 20

VOLUME_AVG_LONG = 50

MIN_VOLUME = 500000

MIN_VOLUME_RATIO = 1.20

# ==================================================
# Scanner
# ==================================================

MIN_PRICE = 100

PASS_TREND_SCORE = 7

WATCH_TREND_SCORE = 6

PASS_RS_RANK = 70

WATCH_RS_RANK = 85

MAX_ADR = 4.0

MAX_ATR_PERCENT = 6.0

MAX_DISTANCE_FROM_PIVOT = 5.0

SAVE_SCANNER_REPORT = True

SCANNER_REPORT_NAME = "scanner_results.csv"

# ==================================================
# Future Features
# ==================================================

ENABLE_VCP_SCAN = False

ENABLE_BREAKOUT_SCAN = False

ENABLE_VOLUME_FILTER = False

ENABLE_PORTFOLIO_MANAGER = False

ENABLE_EXCEL_REPORT = False