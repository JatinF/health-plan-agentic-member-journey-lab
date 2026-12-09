"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Member journeys through one portal",
        "subtitle": "SYNTHETIC_MEMBER_DATA_NOT_A_HEALTH_PLAN. People, clinics, plan guide and "
        "EOBs are fixtures. Amounts come from records, not the model.",
        "rows": [
            {
                "label": "People",
                "color": "gray",
                "boxes": [
                    ("mem", "Member", "chat or voice transcript", "white"),
                    ("rev", "Human reviewer", "approves billing reviews", "white"),
                ],
            },
            {
                "label": "Portal",
                "color": "blue",
                "boxes": [
                    ("api", "FastAPI :8765", "/api/chat · /api/voice", "blue"),
                ],
            },
            {
                "label": "LangGraph workflow (SQLite checkpoints)",
                "color": "orange",
                "boxes": [
                    ("flow", "route → journey → compose", "approve_gate interrupts\n"
                     "billing reviews", "orange"),
                ],
            },
            {
                "label": "MCP servers (MCP Python SDK)",
                "color": "green",
                "boxes": [
                    ("plan", "Plan guide", "sections 4.2 · 5.1 · 6.1", "green"),
                    ("fhir", "FHIR", "FHIR-shaped EOB JSON", "green"),
                    ("prov", "Provider directory", "in-network filter", "green"),
                    ("case", "Cases", "SQLite · pending_approval", "yellow"),
                ],
            },
            {
                "label": "Full blueprint, beyond this local subset",
                "color": "gray",
                "fill": "white",
                "dash": "6 5",
                "boxes": [
                    ("pg", "PostgreSQL + pgvector", None),
                    ("kc", "Keycloak", None),
                    ("syn", "Synthea-scale data", None),
                    ("otel", "OpenTelemetry", None),
                    ("k8s", "Kubernetes", None),
                ],
            },
        ],
        "edges": [
            ("mem", "api", "ask"),
            ("rev", "api", "approve / reject"),
            ("api", "flow", None),
            ("flow", "plan", None),
            ("flow", "fhir", None),
            ("flow", "prov", None),
            ("flow", "case", None),
        ],
        "notes": ["What is implemented and what is not: docs/blueprint-status.md."],
    },
    "sketch-graph": {
        "title": "The LangGraph workflow",
        "subtitle": "src/membercare/graph.py. Every path ends in compose. A billing review "
        "waits at approve_gate until a reviewer decides.",
        "rows": [
            {"label": None, "boxes": [("route", "route", "pick_route", "blue")]},
            {
                "label": None,
                "boxes": [
                    ("ben", "benefits", "PT visits · section 5.1", "green"),
                    ("clm", "claims", "$85 = $75 copay + $10\ndeductible (DEMO-1048)", "green"),
                    ("care", "care", "in-network cardiology", "green"),
                    ("cla", "clarify", "ask again", "gray"),
                    ("act", "action", "billing review", "orange"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("gate", "approve_gate", "interrupt · reviewer decides", "yellow"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("open", "open_case", "tool runs after approval", "green"),
                    ("rej", "reject_case", "case not opened", "red"),
                ],
            },
            {"label": None, "boxes": [("comp", "compose", "answer with sources", "blue")]},
        ],
        "edges": [
            ("route", "ben", None), ("route", "clm", None), ("route", "care", None),
            ("route", "cla", None), ("route", "act", None),
            ("act", "gate", None),
            ("gate", "open", "approved"), ("gate", "rej", "rejected"),
            ("open", "comp", None), ("rej", "comp", None),
        ],
        "notes": ["benefits, claims, care and clarify go straight to compose."],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
