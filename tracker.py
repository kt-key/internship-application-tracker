def add_application(
    records : list[dict],
    company : str,
    role : str,
    status : str = "Applied",
) -> dict:

    company = company.strip()
    role = role.strip()
    status = status.strip() or "Applied"

    if company.strip() != "" and role.strip() != "":
        indv_records = {"company" : company, "role" : role, "status" : status}
        records.append(indv_records)
    else:
        raise ValueError("Company and role cannot be empty.")
    return indv_records
