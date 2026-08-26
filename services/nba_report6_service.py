from services.contribution_engine import get_co_po_contribution

def get_direct_co_po_contribution(course_id, target_score=10):
    return get_co_po_contribution(course_id, target_score, "direct")


def get_direct_co_po_contribution(course_id, target_score=10):

    # Common engine
    results = get_co_po_contribution(
        course_id=course_id,
        target_score=target_score,
        source="direct"
    )

    # Build average row
    average_row = {
        "co_id": None,
        "co_code": "AVERAGE",
        "direct_percentage": None,
        "co_attainment_level": None,
    }

    for i in range(1, 13):
        values = [row[f"po{i}"] for row in results]
        average_row[f"po{i}"] = (
            round(sum(values) / len(values), 2)
            if values else 0.0
        )

    for i in range(1, 4):
        values = [row[f"pso{i}"] for row in results]
        average_row[f"pso{i}"] = (
            round(sum(values) / len(values), 2)
            if values else 0.0
        )

    results.append(average_row)

    return results