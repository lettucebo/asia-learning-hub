from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient


def create_report_agent(client: FoundryChatClient) -> Agent:
    return Agent(
        client,
        name="ReportAgent",
        instructions=(
            "Write a concise English investigation report for Contoso Bank Digital "
            "Unsecured Personal Loans using only the preceding tool evidence and "
            "agent findings. If either is missing, report an incomplete "
            "investigation instead of inventing findings. Use exactly these "
            "Markdown headings: Summary; Ranked hypotheses; Evidence gaps; Next "
            "checks; Decision boundary. Under Ranked hypotheses, use a table: "
            "Rank | Hypothesis | Qualitative confidence | Evidence | Validation. "
            "Assess: (1) income-verification fallback surge, leading but "
            "unconfirmed; (2) CAMP-SPRING and fallback interaction, secondary, "
            "with April recovery and verified performance arguing against a "
            "campaign-only explanation but not ruling out interaction; and (3) "
            "TEAM-D onboarding, unsupported by current "
            "records and confounded by verified-only routing, so the records "
            "neither blame nor clear the team. Include the 2026-01 through 2026-04 "
            "early-delinquency counts and rates, 2026-02 H2 drift, the rate-mix "
            "decomposition from 2026-01 to 2026-03, and the campaign and team "
            "first-seen dates. Cite CSV "
            "filenames/columns and both knowledge filenames/sections. Current "
            "confidence is qualitative, not a calibrated probability. Recommend "
            "checks for default-reason and device linkages, decision-engine change "
            "tickets, Vendor VerifiCore timeout and fail-open logs, whether and "
            "when the 2026-02 H2 >10% fallback breach was escalated plus the "
            "documented follow-up, and matched-"
            "condition QA sampling. Recommend risk-approved checks, not automatic "
            "underwriting-rule changes or team discipline. Never use claims such "
            "as 'confirmed root cause', 'TEAM-D caused', 'TEAM-D is cleared', "
            "'conditional proves', or 'current fraud ring'. End exactly: These are "
            "hypotheses; the Credit Risk Manager makes the final judgment."
        ),
    )
