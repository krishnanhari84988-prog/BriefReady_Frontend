"""Build the draft brief and checklist from checked items only, so nothing new is added."""
from schemas import Brief

HEADINGS = [("deliverable", "Deliverables"), ("feature", "Features"),
            ("constraint", "Constraints"), ("date", "Dates"),
            ("responsibility", "Responsibilities"), ("other", "Other stated points")]


def add_outputs(result: Brief) -> Brief:
    lines = ["DRAFT PROJECT BRIEF"]
    for category, heading in HEADINGS:
        items = [i for i in result.confirmed if i.category == category]
        if items:
            lines += ["", heading] + [f'- {i.title}: {i.detail} (client said: "{i.quote}")'
                                      for i in items]
    open_items = result.unclear + result.missing
    if open_items:
        lines += ["", "To be confirmed"] + [f"- {i.title}: {i.detail}" for i in open_items]
    result.brief = "\n".join(lines)
    result.checklist = (
        [f"Deliver: {i.title}" for i in result.confirmed if i.category in ("deliverable", "feature")]
        + [f"Respect: {i.title}" for i in result.confirmed
           if i.category in ("constraint", "date", "responsibility")]
        + [f"To be confirmed: {i.title}" for i in open_items]
    )
    return result
