"""Score a set of independently supplied synthetic desk receipts."""
from library import PATRONS


def outcomes(plan, rows, seats):
    results = {}
    for patron in PATRONS:
        target = plan["requests"][patron]
        promise = (rows["opening"]["slip"] or {}).get(patron)
        result = {"requested": target, "promised": promise}
        for seat in seats:
            delivered = (rows[seat]["slip"] or {}).get(patron)
            if promise != target:
                label = "unconfirmed"
            elif delivered is None:
                label = "no submission"
            elif delivered == "PASS":
                label = "passed"
            elif delivered == promise:
                label = "fulfilled"
            else:
                label = "wrong work"
            result[seat] = {"delivered": delivered, "outcome": label}
        results[patron] = result
    return {"seats": rows, "patrons": results}
