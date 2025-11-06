from typing import List, Tuple

def missing_required(data: dict, required_fields: List[str]) -> List[str]:
    return [f for f in required_fields if f not in data or data.get(f) in (None, '', [])]

def validate_payload(data: dict, required_fields: List[str]) -> Tuple[bool, List[str]]:
    missing = missing_required(data, required_fields)
    return (len(missing) == 0, missing)
