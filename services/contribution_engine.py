from services.attainment_service import (
    calculate_co_attainment_percentage,
)

from services.indirect_attainment_service import (
    get_indirect_attainment,
)

from services.final_attainment_service import (
    calculate_final_co_attainment,
)

from services.co_po_service import (
    get_course_mappings,
)


def get_attainment_level(percentage):
    """
    Convert attainment percentage into NBA attainment level.
    """

    if percentage >= 70:
        return 3

    elif percentage >= 60:
        return 2

    return 1


def get_source_attainment(course_id, target_score, source):

    print("SOURCE =", source)

    if source == "direct":
        return calculate_co_attainment_percentage(
            course_id,
            target_score
        )

    elif source == "indirect":

        rows = get_indirect_attainment(course_id)

        result = {}

        for row in rows:
            result[row["co_id"]] = {
                "percentage": row["indirect_percentage"],
                "co_code": ""
            }

        return result

    elif source == "final":

        rows = calculate_final_co_attainment(
            course_id,
            target_score
        )

        result = {}

        for co_id, row in rows.items():
            result[co_id] = {
                "percentage": row["final"],
                "co_code": row["co_code"]
            }

        return result

    raise Exception("Invalid contribution source.")

def get_co_po_contribution(
    course_id,
    target_score=10,
    source="direct"
):

    attainment = get_source_attainment(
        course_id,
        target_score,
        source
    )

    mappings = get_course_mappings(course_id)

    results = []

    po_totals = {
        f"po{i}": 0
        for i in range(1, 13)
    }

    pso_totals = {
        f"pso{i}": 0
        for i in range(1, 4)
    }

    count = 0

    for mapping in mappings:

        co_id = mapping["co_id"]

        if co_id not in attainment:
            continue

        percentage = attainment[co_id]["percentage"]

        level = get_attainment_level(
            percentage
        )

        row = {

            "co_id": co_id,

            #"co_code": attainment[co_id].get("co_code") or mapping["co_code"],
            "co_code": attainment[co_id]["co_code"],

            "percentage": percentage,

            "attainment_level": level
        }

        for i in range(1, 13):

            value = round(
                level * mapping[f"po{i}"] / 3,
                2
            )

            row[f"po{i}"] = value

            po_totals[f"po{i}"] += value

        for i in range(1, 4):

            value = round(
                level * mapping[f"pso{i}"] / 3,
                2
            )

            row[f"pso{i}"] = value

            pso_totals[f"pso{i}"] += value

        results.append(row)

        count += 1

    if count:

        average = {

            "co_code": "AVERAGE",

            "percentage": None,

            "attainment_level": None
        }

        for i in range(1, 13):

            average[f"po{i}"] = round(
                po_totals[f"po{i}"] / count,
                2
            )

        for i in range(1, 4):

            average[f"pso{i}"] = round(
                pso_totals[f"pso{i}"] / count,
                2
            )

        results.append(
            average
        )

    return results


from services.contribution_engine import (
    get_co_po_contribution
)


def get_direct_co_po_contribution(
    course_id,
    target_score=10
):

    return get_co_po_contribution(
        course_id,
        target_score,
        source="direct"
    )


from services.contribution_engine import (
    get_co_po_contribution
)


def get_indirect_co_po_contribution(
    course_id,
    target_score=10
):

    return get_co_po_contribution(
        course_id,
        target_score,
        source="indirect"
    )


from services.contribution_engine import (
    get_co_po_contribution
)


def get_final_co_po_contribution(
    course_id,
    target_score=10
):

    return get_co_po_contribution(
        course_id,
        target_score,
        source="final"
    )