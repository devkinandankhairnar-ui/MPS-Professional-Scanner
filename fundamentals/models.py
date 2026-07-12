"""
MPS Professional Scanner
Fundamental Data Models

Sprint-09A
Version : v0.9.0
"""

from dataclasses import dataclass, field
from typing import List, Optional


# ---------------------------------------------------------
# Basic Company Information
# ---------------------------------------------------------

@dataclass
class CompanyInfo:

    symbol: str

    company_name: str = ""

    sector: str = ""

    industry: str = ""

    market_cap: float = 0.0


# ---------------------------------------------------------
# Quarterly Holding
# ---------------------------------------------------------

@dataclass
class HoldingQuarter:

    quarter: str

    promoter: float = 0.0

    fii: float = 0.0

    dii: float = 0.0

    mutual_fund: float = 0.0

    public: float = 0.0

    others: float = 0.0

    pledged: float = 0.0


# ---------------------------------------------------------
# Quarterly Financial
# ---------------------------------------------------------

@dataclass
class FinancialQuarter:

    quarter: str

    sales: float = 0.0

    operating_profit: float = 0.0

    net_profit: float = 0.0

    eps: float = 0.0

    roe: float = 0.0

    roce: float = 0.0

    debt_equity: float = 0.0


# ---------------------------------------------------------
# Complete Fundamental Data
# ---------------------------------------------------------

@dataclass
class FundamentalData:

    company: CompanyInfo

    holdings: List[HoldingQuarter] = field(default_factory=list)

    financials: List[FinancialQuarter] = field(default_factory=list)

    last_updated: Optional[str] = None