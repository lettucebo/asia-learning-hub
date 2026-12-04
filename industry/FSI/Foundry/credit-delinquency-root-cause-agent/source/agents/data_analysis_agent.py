import json
import math
from collections import Counter
from pathlib import Path

import pandas as pd
from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient

BASE = Path(__file__).resolve().parents[2]
MONTHS = ["2026-01", "2026-02", "2026-03", "2026-04"]
PRODUCT = "Unsecured Personal Loan"
CHANNEL = "Digital"
DPD_COLUMN = "ever_30dpd_within_90d"

LOAN_COLUMNS = [
    "loan_id",
    "vintage_month",
    "origination_date",
    "product",
    "channel",
    "loan_amount_usd",
    "credit_score_band",
    "dti_pct",
    "income_verification_method",
    "campaign_code",
    "prelaunch_risk_review",
    "review_team",
    DPD_COLUMN,
]
PORTFOLIO_COLUMNS = [
    "vintage_month",
    "product",
    "channel",
    "loans_booked",
    "booked_principal_usd",
    "avg_loan_amount_usd",
    "avg_apr_pct",
    "approval_rate",
    "early_dq_actual_90d",
]
RISK_COLUMNS = [
    "vintage_month",
    "product",
    "channel",
    "early_dq_target_90d",
    "early_dq_actual_90d",
    "customer_complaints",
    "verification_vendor",
    "verification_service",
    "risk_rating",
]

EXPECTED_HEADLINE = {
    "2026-01": (1000, 20, 940, 15, 60, 5),
    "2026-02": (1000, 25, 890, 15, 110, 10),
    "2026-03": (1000, 48, 620, 10, 380, 38),
    "2026-04": (1000, 21, 930, 15, 70, 6),
}
EXPECTED_HALF_MONTH = {
    ("2026-01", "H1"): (500, 10, 30),
    ("2026-01", "H2"): (500, 10, 30),
    ("2026-02", "H1"): (500, 10, 30),
    ("2026-02", "H2"): (500, 15, 80),
    ("2026-03", "H1"): (500, 24, 190),
    ("2026-03", "H2"): (500, 24, 190),
    ("2026-04", "H1"): (500, 11, 45),
    ("2026-04", "H2"): (500, 10, 25),
}
EXPECTED_CAMPAIGN = {
    ("2026-01", "CAMP-STD", "stated_fallback"): (60, 5),
    ("2026-01", "CAMP-STD", "verified"): (940, 15),
    ("2026-02", "CAMP-STD", "stated_fallback"): (110, 10),
    ("2026-02", "CAMP-STD", "verified"): (890, 15),
    ("2026-03", "CAMP-SPRING", "stated_fallback"): (160, 18),
    ("2026-03", "CAMP-SPRING", "verified"): (240, 4),
    ("2026-03", "CAMP-STD", "stated_fallback"): (220, 20),
    ("2026-03", "CAMP-STD", "verified"): (380, 6),
    ("2026-04", "CAMP-SPRING", "stated_fallback"): (30, 3),
    ("2026-04", "CAMP-SPRING", "verified"): (370, 6),
    ("2026-04", "CAMP-STD", "stated_fallback"): (40, 3),
    ("2026-04", "CAMP-STD", "verified"): (560, 9),
}
EXPECTED_BANDS = {
    ("CAMP-STD", "660-699"): 768,
    ("CAMP-STD", "700-739"): 1152,
    ("CAMP-STD", "740-779"): 864,
    ("CAMP-STD", "780+"): 416,
    ("CAMP-SPRING", "660-699"): 232,
    ("CAMP-SPRING", "700-739"): 280,
    ("CAMP-SPRING", "740-779"): 200,
    ("CAMP-SPRING", "780+"): 88,
}
EXPECTED_HIGH_FALLBACK = {
    ("2026-01", "H1"): 0,
    ("2026-01", "H2"): 0,
    ("2026-02", "H1"): 0,
    ("2026-02", "H2"): 20,
    ("2026-03", "H1"): 76,
    ("2026-03", "H2"): 76,
    ("2026-04", "H1"): 5,
    ("2026-04", "H2"): 0,
}
# (all loans, delinquent, verified loans, verified delinquent, fallback loans, fallback delinquent)
EXPECTED_TEAMS = {
    ("2026-01", "AUTO"): (480, 7, 480, 7, 0, 0),
    ("2026-01", "TEAM-A"): (180, 4, 160, 2, 20, 2),
    ("2026-01", "TEAM-B"): (170, 5, 150, 3, 20, 2),
    ("2026-01", "TEAM-C"): (170, 4, 150, 3, 20, 1),
    ("2026-02", "AUTO"): (450, 7, 450, 7, 0, 0),
    ("2026-02", "TEAM-A"): (187, 6, 150, 2, 37, 4),
    ("2026-02", "TEAM-B"): (182, 6, 145, 3, 37, 3),
    ("2026-02", "TEAM-C"): (181, 6, 145, 3, 36, 3),
    ("2026-03", "AUTO"): (300, 5, 300, 5, 0, 0),
    ("2026-03", "TEAM-A"): (197, 14, 70, 1, 127, 13),
    ("2026-03", "TEAM-B"): (192, 14, 65, 1, 127, 13),
    ("2026-03", "TEAM-C"): (191, 13, 65, 1, 126, 12),
    ("2026-03", "TEAM-D"): (120, 2, 120, 2, 0, 0),
    ("2026-04", "AUTO"): (460, 7, 460, 7, 0, 0),
    ("2026-04", "TEAM-A"): (129, 4, 105, 2, 24, 2),
    ("2026-04", "TEAM-B"): (128, 4, 105, 2, 23, 2),
    ("2026-04", "TEAM-C"): (123, 3, 100, 1, 23, 2),
    ("2026-04", "TEAM-D"): (160, 3, 160, 3, 0, 0),
}


def _rates(frame: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    return (
        frame.groupby(keys, sort=True)
        .agg(loans=(DPD_COLUMN, "size"), delinquent=(DPD_COLUMN, "sum"))
        .reset_index()
    )


def _pct(delinq: int, loans: int) -> float:
    return round(100.0 * delinq / loans, 2)


def _exact_integer(value: object, field: str) -> int:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must be an integer.") from exc
    if not math.isfinite(number) or not number.is_integer():
        raise ValueError(f"{field} must be an integer.")
    return int(number)


def _validate_frame_shapes(
    loans: pd.DataFrame,
    portfolio: pd.DataFrame,
    risk: pd.DataFrame,
) -> None:
    if loans.shape != (4000, 13) or loans.columns.tolist() != LOAN_COLUMNS:
        raise ValueError("loan_originations.csv: require 4,000 rows and the 13 documented columns.")
    if portfolio.shape != (16, 9) or portfolio.columns.tolist() != PORTFOLIO_COLUMNS:
        raise ValueError("portfolio_monthly_summary.csv: require 16 rows and 9 documented columns.")
    if risk.shape != (16, 9) or risk.columns.tolist() != RISK_COLUMNS:
        raise ValueError("risk_monitoring_metrics.csv: require 16 rows and 9 documented columns.")
    if loans.isna().any().any() or portfolio.isna().any().any() or risk.isna().any().any():
        raise ValueError("The supplied CSV files must not contain null values.")
    if loans["loan_id"].duplicated().any():
        raise ValueError("loan_originations.csv: loan_id values must be unique.")
    key = ["vintage_month", "product", "channel"]
    if portfolio.duplicated(key).any() or risk.duplicated(key).any():
        raise ValueError("Monthly CSV files require a unique (vintage_month, product, channel) key.")


def _validate_scope_and_dates(loans: pd.DataFrame) -> pd.Series:
    if not (
        loans["product"].eq(PRODUCT).all()
        and loans["channel"].eq(CHANNEL).all()
        and loans["vintage_month"].isin(MONTHS).all()
    ):
        raise ValueError(
            "All 4,000 loan rows must be Digital Unsecured Personal Loan records "
            "for 2026-01 through 2026-04."
        )
    dates = pd.to_datetime(
        loans["origination_date"], format="%Y-%m-%d", errors="raise"
    )
    if (
        not dates.dt.strftime("%Y-%m").eq(loans["vintage_month"]).all()
        or dates.dt.dayofweek.ge(5).any()
        or dates.dt.strftime("%Y-%m-%d").eq("2026-01-01").any()
    ):
        raise ValueError(
            "origination_date must be a business day matching vintage_month; "
            "2026-01-01 is excluded."
        )
    if not loans["vintage_month"].value_counts().reindex(MONTHS, fill_value=0).eq(1000).all():
        raise ValueError("Each vintage_month must contain exactly 1,000 loans.")
    return dates


def _validate_values(loans: pd.DataFrame) -> None:
    allowed = {
        "income_verification_method": {
            "verified_payroll",
            "verified_bank",
            "stated_fallback",
        },
        "campaign_code": {"CAMP-STD", "CAMP-SPRING"},
        "prelaunch_risk_review": {"approved", "conditional"},
        "review_team": {"AUTO", "TEAM-A", "TEAM-B", "TEAM-C", "TEAM-D"},
        "credit_score_band": {"660-699", "700-739", "740-779", "780+"},
    }
    for column, values in allowed.items():
        if not loans[column].isin(values).all():
            raise ValueError(f"{column}: unexpected value; expected {sorted(values)}.")
    for month in MONTHS:
        methods = set(loans.loc[loans["vintage_month"].eq(month), "income_verification_method"])
        if methods != allowed["income_verification_method"]:
            raise ValueError(f"{month}: each income verification method must be present.")
    if (
        not pd.api.types.is_integer_dtype(loans[DPD_COLUMN])
        or not loans[DPD_COLUMN].isin([0, 1]).all()
        or not pd.api.types.is_integer_dtype(loans["loan_amount_usd"])
        or not loans["loan_amount_usd"].gt(0).all()
        or not loans["loan_amount_usd"].mod(500).eq(0).all()
        or not loans["dti_pct"].between(8.0, 43.0).all()
    ):
        raise ValueError(
            "Loan outcome must be 0/1, loan_amount_usd must be a positive $500 "
            "multiple, and dti_pct must be 8.0-43.0."
        )
    campaign_review = pd.crosstab(
        loans["campaign_code"], loans["prelaunch_risk_review"]
    )
    expected_review = {"CAMP-STD": "approved", "CAMP-SPRING": "conditional"}
    for campaign, review in expected_review.items():
        other = "conditional" if review == "approved" else "approved"
        if campaign not in campaign_review.index or campaign_review.at[campaign, other] != 0:
            raise ValueError(
                f"Campaign {campaign} must map only to prelaunch_risk_review={review}."
            )


def _validate_frozen_counts(loans: pd.DataFrame) -> None:
    for month, expected in EXPECTED_HEADLINE.items():
        frame = loans.loc[loans["vintage_month"].eq(month)]
        verified = frame.loc[frame["verification_group"].eq("verified"), DPD_COLUMN]
        fallback = frame.loc[frame["verification_group"].eq("stated_fallback"), DPD_COLUMN]
        actual = (
            len(frame),
            int(frame[DPD_COLUMN].sum()),
            len(verified),
            int(verified.sum()),
            len(fallback),
            int(fallback.sum()),
        )
        if actual != expected:
            raise ValueError(f"{month}: headline counts changed; expected {expected}, got {actual}.")

    half = _rates(
        loans,
        ["vintage_month", "half_month"],
    )
    for row in half.itertuples(index=False):
        key = (row.vintage_month, row.half_month)
        fallback = loans.loc[
            loans["vintage_month"].eq(row.vintage_month)
            & loans["half_month"].eq(row.half_month)
            & loans["verification_group"].eq("stated_fallback")
        ]
        actual = (int(row.loans), int(row.delinquent), len(fallback))
        if EXPECTED_HALF_MONTH.get(key) != actual:
            raise ValueError(f"{key}: half-month counts changed.")

    campaign = {
        (row.vintage_month, row.campaign_code, row.verification_group): (
            int(row.loans),
            int(row.delinquent),
        )
        for row in _rates(
            loans, ["vintage_month", "campaign_code", "verification_group"]
        ).itertuples(index=False)
    }
    if campaign != EXPECTED_CAMPAIGN:
        raise ValueError("Campaign x verification counts do not match the frozen matrix.")

    bands = Counter(
        (campaign, band)
        for campaign, band in zip(
            loans["campaign_code"], loans["credit_score_band"], strict=True
        )
    )
    if dict(bands) != EXPECTED_BANDS:
        raise ValueError("Campaign score-band mix does not match the frozen matrix.")

    for key, expected in EXPECTED_HIGH_FALLBACK.items():
        month, half = key
        actual = int(
            (
                loans["vintage_month"].eq(month)
                & loans["half_month"].eq(half)
                & loans["verification_group"].eq("stated_fallback")
                & loans["loan_amount_usd"].gt(15000)
            ).sum()
        )
        if actual != expected:
            raise ValueError(
                f"{key}: fallback loans above $15,000 changed; "
                f"expected {expected}, got {actual}."
            )

    for key, expected in EXPECTED_TEAMS.items():
        month, team = key
        frame = loans.loc[
            loans["vintage_month"].eq(month) & loans["review_team"].eq(team)
        ]
        verified = frame.loc[frame["verification_group"].eq("verified")]
        fallback = frame.loc[frame["verification_group"].eq("stated_fallback")]
        actual = (
            len(frame),
            int(frame[DPD_COLUMN].sum()),
            len(verified),
            int(verified[DPD_COLUMN].sum()),
            len(fallback),
            int(fallback[DPD_COLUMN].sum()),
        )
        if actual != expected:
            raise ValueError(f"{key}: team counts changed; expected {expected}, got {actual}.")

    if (
        not loans.loc[loans["review_team"].eq("TEAM-D"), "origination_date"]
        .min()
        == "2026-03-11"
    ):
        raise ValueError("TEAM-D must first appear on 2026-03-11.")
    if (
        loans.loc[loans["campaign_code"].eq("CAMP-SPRING"), "origination_date"].min()
        != "2026-03-02"
    ):
        raise ValueError("CAMP-SPRING must first appear on 2026-03-02.")


def _validate_reconciliation(
    loans: pd.DataFrame, portfolio: pd.DataFrame, risk: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    mask = portfolio["product"].eq(PRODUCT) & portfolio["channel"].eq(CHANNEL)
    target_portfolio = portfolio.loc[mask].sort_values("vintage_month").set_index("vintage_month")
    mask = risk["product"].eq(PRODUCT) & risk["channel"].eq(CHANNEL)
    target_risk = risk.loc[mask].sort_values("vintage_month").set_index("vintage_month")
    if target_portfolio.index.tolist() != MONTHS or target_risk.index.tolist() != MONTHS:
        raise ValueError(
            "Each monthly CSV must contain exactly one Digital Unsecured Personal "
            "Loan row per 2026-01 through 2026-04."
        )

    for month in MONTHS:
        frame = loans.loc[loans["vintage_month"].eq(month)]
        principal = int(frame["loan_amount_usd"].sum())
        actual_rate = frame[DPD_COLUMN].mean()
        expected_risk = {
            "2026-01": ("Low", 19),
            "2026-02": ("Medium", 24),
            "2026-03": ("High", 47),
            "2026-04": ("Low", 21),
        }[month]
        booked_loans = _exact_integer(
            target_portfolio.at[month, "loans_booked"], f"{month}.loans_booked"
        )
        booked_principal = _exact_integer(
            target_portfolio.at[month, "booked_principal_usd"],
            f"{month}.booked_principal_usd",
        )
        complaints = _exact_integer(
            target_risk.at[month, "customer_complaints"],
            f"{month}.customer_complaints",
        )
        if (
            booked_loans != 1000
            or booked_principal != principal
            or not math.isclose(
                float(target_portfolio.at[month, "avg_loan_amount_usd"]),
                principal / 1000,
                abs_tol=1e-9,
            )
            or not math.isclose(
                float(target_portfolio.at[month, "early_dq_actual_90d"]),
                actual_rate,
                abs_tol=1e-12,
            )
            or not math.isclose(
                float(target_risk.at[month, "early_dq_actual_90d"]),
                actual_rate,
                abs_tol=1e-12,
            )
            or not math.isclose(
                float(target_risk.at[month, "early_dq_target_90d"]),
                0.025,
                abs_tol=1e-12,
            )
            or str(target_risk.at[month, "verification_vendor"])
            != "Vendor VerifiCore"
            or str(target_risk.at[month, "verification_service"])
            != "Payroll & Bank Verification"
            or (
                str(target_risk.at[month, "risk_rating"]),
                complaints,
            )
            != expected_risk
        ):
            raise ValueError(
                f"{month}: loan-level counts, principal, and early-delinquency rate "
                "must reconcile to both monthly CSV target rows."
            )
    return target_portfolio, target_risk


def _build_evidence(
    loans: pd.DataFrame,
    target_portfolio: pd.DataFrame,
    target_risk: pd.DataFrame,
) -> dict[str, object]:
    vintage_scorecard = []
    for row in _rates(loans, ["vintage_month"]).itertuples(index=False):
        month = row.vintage_month
        fallback = loans.loc[
            loans["vintage_month"].eq(month)
            & loans["verification_group"].eq("stated_fallback")
        ]
        vintage_scorecard.append(
            {
                "vintage_month": month,
                "loans": int(row.loans),
                "delinquent": int(row.delinquent),
                "early_dq_rate_pct": _pct(int(row.delinquent), int(row.loans)),
                "target_rate_pct": round(
                    100 * float(target_risk.at[month, "early_dq_target_90d"]), 2
                ),
                "stated_fallback_share_pct": _pct(len(fallback), int(row.loans)),
                "risk_rating": str(target_risk.at[month, "risk_rating"]),
                "verification_vendor": str(
                    target_risk.at[month, "verification_vendor"]
                ),
                "booked_principal_usd": int(
                    target_portfolio.at[month, "booked_principal_usd"]
                ),
            }
        )

    half_month_trend = []
    for row in _rates(loans, ["vintage_month", "half_month"]).itertuples(index=False):
        fallback = loans.loc[
            loans["vintage_month"].eq(row.vintage_month)
            & loans["half_month"].eq(row.half_month)
            & loans["verification_group"].eq("stated_fallback")
        ]
        half_month_trend.append(
            {
                "period": f"{row.vintage_month} {row.half_month}",
                "loans": int(row.loans),
                "delinquent": int(row.delinquent),
                "early_dq_rate_pct": _pct(int(row.delinquent), int(row.loans)),
                "stated_fallback_loans": len(fallback),
                "stated_fallback_share_pct": _pct(len(fallback), int(row.loans)),
            }
        )

    verification_by_vintage = [
        {
            "vintage_month": str(row.vintage_month),
            "verification_group": str(row.verification_group),
            "loans": int(row.loans),
            "delinquent": int(row.delinquent),
            "early_dq_rate_pct": _pct(int(row.delinquent), int(row.loans)),
        }
        for row in _rates(
            loans, ["vintage_month", "verification_group"]
        ).itertuples(index=False)
    ]

    jan = loans.loc[loans["vintage_month"].eq("2026-01")]
    mar = loans.loc[loans["vintage_month"].eq("2026-03")]
    jan_f = jan.loc[jan["verification_group"].eq("stated_fallback")]
    jan_v = jan.loc[jan["verification_group"].eq("verified")]
    mar_f = mar.loc[mar["verification_group"].eq("stated_fallback")]
    mar_v = mar.loc[mar["verification_group"].eq("verified")]
    wf0, wf1 = len(jan_f) / 1000, len(mar_f) / 1000
    rf0, rf1 = float(jan_f[DPD_COLUMN].mean()), float(mar_f[DPD_COLUMN].mean())
    rv0, rv1 = float(jan_v[DPD_COLUMN].mean()), float(mar_v[DPD_COLUMN].mean())
    mix_effect = ((wf1 - wf0) * (rf0 + rf1 - rv0 - rv1) / 2) * 100
    fallback_rate_effect = ((wf0 + wf1) / 2) * (rf1 - rf0) * 100
    verified_rate_effect = (((1 - wf0) + (1 - wf1)) / 2) * (rv1 - rv0) * 100
    rate_effect = fallback_rate_effect + verified_rate_effect
    total_change = (float(mar[DPD_COLUMN].mean()) - float(jan[DPD_COLUMN].mean())) * 100

    campaign_verification = [
        {
            "vintage_month": str(row.vintage_month),
            "campaign_code": str(row.campaign_code),
            "verification_group": str(row.verification_group),
            "loans": int(row.loans),
            "delinquent": int(row.delinquent),
            "early_dq_rate_pct": _pct(int(row.delinquent), int(row.loans)),
            "prelaunch_risk_review": (
                "approved" if row.campaign_code == "CAMP-STD" else "conditional"
            ),
            "review_label_scope": "campaign_level_once",
        }
        for row in _rates(
            loans,
            ["vintage_month", "campaign_code", "verification_group"],
        ).itertuples(index=False)
    ]

    score_band_mix = []
    for row in (
        loans.groupby(["campaign_code", "credit_score_band"], sort=True)
        .size()
        .reset_index(name="loans")
        .itertuples(index=False)
    ):
        denominator = 3200 if row.campaign_code == "CAMP-STD" else 800
        score_band_mix.append(
            {
                "campaign_code": str(row.campaign_code),
                "credit_score_band": str(row.credit_score_band),
                "loans": int(row.loans),
                "share_pct": _pct(int(row.loans), denominator),
            }
        )

    team_scorecard = []
    for key in sorted(EXPECTED_TEAMS):
        month, team = key
        frame = loans.loc[
            loans["vintage_month"].eq(month) & loans["review_team"].eq(team)
        ]
        verified = frame.loc[frame["verification_group"].eq("verified")]
        fallback = frame.loc[frame["verification_group"].eq("stated_fallback")]
        team_scorecard.append(
            {
                "vintage_month": month,
                "review_team": team,
                "loans": len(frame),
                "delinquent": int(frame[DPD_COLUMN].sum()),
                "early_dq_rate_pct": _pct(int(frame[DPD_COLUMN].sum()), len(frame)),
                "verified_loans": len(verified),
                "verified_delinquent": int(verified[DPD_COLUMN].sum()),
                "stated_fallback_loans": len(fallback),
                "stated_fallback_share_pct": _pct(len(fallback), len(frame)),
            }
        )

    return {
        "scope": (
            "Contoso Bank, Digital Unsecured Personal Loan, 2026-01 through "
            "2026-04; 4,000 booked loans, USD"
        ),
        "metric_definition": (
            "ever_30dpd_within_90d: count of booked loans that reached at least "
            "30 DPD at any time within 90 calendar days of origination; as-of "
            "2026-08-05; loan-count cohort rate, not a day-90 snapshot, charge-off, "
            "or 90+ DPD NPL"
        ),
        "sources": [
            "data/loan_originations.csv",
            "data/portfolio_monthly_summary.csv",
            "data/risk_monitoring_metrics.csv",
        ],
        "vintage_scorecard": vintage_scorecard,
        "half_month_trend": half_month_trend,
        "verification_by_vintage": verification_by_vintage,
        "rate_mix_decomposition_mar_vs_jan": {
            "total_change_pp": round(total_change, 2),
            "fallback_mix_effect_pp": round(mix_effect, 2),
            "fallback_mix_share_of_total_pct": round(100 * mix_effect / total_change, 1),
            "rate_effect_pp": round(rate_effect, 2),
            "fallback_rate_effect_pp": round(fallback_rate_effect, 2),
            "verified_rate_effect_pp": round(verified_rate_effect, 2),
        },
        "campaign_verification_by_vintage": campaign_verification,
        "campaign_first_seen": {
            campaign: str(
                loans.loc[loans["campaign_code"].eq(campaign), "origination_date"].min()
            )
            for campaign in sorted(loans["campaign_code"].unique())
        },
        "score_band_mix_by_campaign": score_band_mix,
        "team_scorecard": team_scorecard,
        "team_first_seen": {
            team: str(loans.loc[loans["review_team"].eq(team), "origination_date"].min())
            for team in sorted(loans["review_team"].unique())
        },
        "unavailable_evidence": [
            "decision-engine change tickets",
            "Vendor VerifiCore timeout and fail-open logs",
            "fallback KRI alert and escalation records",
            "borrower cash-flow or reverified income evidence",
            "default reason codes (never-paid or fraud versus ability-to-pay)",
            "device and contact linkage records",
            "controlled matched-condition campaign and TEAM-D QA sampling",
        ],
    }


@tool
def analyze_portfolio_data() -> str:
    """Validate and calculate Contoso Bank evidence from the three supplied CSV files."""
    loans = pd.read_csv(BASE / "data" / "loan_originations.csv")
    portfolio = pd.read_csv(BASE / "data" / "portfolio_monthly_summary.csv")
    risk = pd.read_csv(BASE / "data" / "risk_monitoring_metrics.csv")
    _validate_frame_shapes(loans, portfolio, risk)
    dates = _validate_scope_and_dates(loans)
    _validate_values(loans)

    loans["verification_group"] = loans["income_verification_method"].map(
        {
            "verified_payroll": "verified",
            "verified_bank": "verified",
            "stated_fallback": "stated_fallback",
        }
    )
    loans["half_month"] = dates.dt.day.le(15).map({True: "H1", False: "H2"})
    _validate_frozen_counts(loans)
    target_portfolio, target_risk = _validate_reconciliation(loans, portfolio, risk)
    return json.dumps(
        _build_evidence(loans, target_portfolio, target_risk),
        allow_nan=False,
        separators=(",", ":"),
    )


def create_data_agent(client: FoundryChatClient) -> Agent:
    return Agent(
        client,
        name="DataAnalysisAgent",
        tools=[analyze_portfolio_data],
        default_options={"tool_choice": "required"},
        instructions=(
            "Call analyze_portfolio_data once before answering. Use only its JSON "
            "evidence for Contoso Bank Digital Unsecured Personal Loans. State the "
            "ever_30dpd_within_90d definition and 2026-08-05 cut-off. Cite CSV "
            "filenames and columns, and give exact delinquent/loans counts beside "
            "every rate; use count-weighted rates, never an average of rates. Treat "
            "the 10% fallback guardrail and 2.5% early-delinquency target as "
            "portfolio monitoring thresholds. Explain the 2026-02 H2 fallback drift, "
            "the rate-mix "
            "decomposition from 2026-01 to 2026-03, the April recovery while "
            "CAMP-SPRING remained active, "
            "and why team comparisons must use verified_loans/verified_delinquent "
            "because routing into stated_fallback queues was not randomized. "
            "prelaunch_risk_review=conditional is one campaign-level label, not "
            "thousands of independent reviews. Associations do not prove causes; "
            "never blame or clear any team. List unavailable_evidence and preserve "
            "the exact counts and first-seen dates for ReportAgent."
        ),
    )
