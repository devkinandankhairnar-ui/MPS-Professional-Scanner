"""
MPS Professional Scanner
Fundamental Parser

Sprint-09A
Version : v0.9.0
"""

from fundamentals.models import (
    CompanyInfo,
    HoldingQuarter,
    FinancialQuarter,
    FundamentalData,
)


class FundamentalParser:
    """
    Converts raw provider data
    into FundamentalData model.
    """

    @staticmethod
    def parse(raw: dict) -> FundamentalData:

        # --------------------------------------------------
        # Company Information
        # --------------------------------------------------

        company = CompanyInfo(

            symbol=raw.get("symbol", ""),

            company_name=raw.get("company_name", ""),

            sector=raw.get("sector", ""),

            industry=raw.get("industry", ""),

            market_cap=float(raw.get("market_cap", 0)),
        )

        # --------------------------------------------------
        # Ownership History
        # --------------------------------------------------

        holdings = []

        for item in raw.get("holdings", []):

            holdings.append(

                HoldingQuarter(

                    quarter=item.get("quarter", ""),

                    promoter=float(item.get("promoter", 0)),

                    fii=float(item.get("fii", 0)),

                    dii=float(item.get("dii", 0)),

                    mutual_fund=float(item.get("mutual_fund", 0)),

                    public=float(item.get("public", 0)),

                    others=float(item.get("others", 0)),

                    pledged=float(item.get("pledged", 0)),
                )
            )

        # --------------------------------------------------
        # Financial History
        # --------------------------------------------------

        financials = []

        for item in raw.get("financials", []):

            financials.append(

                FinancialQuarter(

                    quarter=item.get("quarter", ""),

                    sales=float(item.get("sales", 0)),

                    operating_profit=float(
                        item.get(
                            "operating_profit",
                            0,
                        )
                    ),

                    net_profit=float(
                        item.get(
                            "net_profit",
                            0,
                        )
                    ),

                    eps=float(item.get("eps", 0)),

                    roe=float(item.get("roe", 0)),

                    roce=float(item.get("roce", 0)),

                    debt_equity=float(
                        item.get(
                            "debt_equity",
                            0,
                        )
                    ),
                )
            )

        # --------------------------------------------------
        # Return Model
        # --------------------------------------------------

        return FundamentalData(

            company=company,

            holdings=holdings,

            financials=financials,

            last_updated=raw.get("last_updated"),
        )