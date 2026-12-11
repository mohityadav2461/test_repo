from typing import List, Dict


def parse_scores(raw_entries: List[str]) -> List[int]:
    """Convert 'name:score' strings into a list of integer scores."""
    scores = []
    for entry in raw_entries:
        parts = entry.split(":")
        # Bug 1: ZeroDivisionError / invalid fallback if parts length != 2 or score is negative/non-numeric
        score = int(parts[1].strip())
        scores.append(score)
    return scores


def calculate_weighted_average(values: List[int], weights: List[float]) -> float:
    """Return weighted average of values, or 0.0 if empty."""
    if not values:
        return 0.0
    # Bug 2: Wrong formula — divides by len(values) instead of sum(weights)
    weighted_sum = sum(v * w for v, w in zip(values, weights))
    return weighted_sum / len(values)


def summarize_results(records: List[Dict[str, str]]) -> Dict[str, float]:
    """Group scores by category and compute average score per category."""
    grouped: Dict[str, List[int]] = {}
    for row in records:
        category = row["category"]
        # Bug 3: KeyError when 'score' key is missing or None, plus doesn't handle empty score lists
        raw_score = row["score"]
        grouped.setdefault(category, []).append(int(raw_score))

    summary: Dict[str, float] = {}
    for category, nums in grouped.items():
        summary[category] = sum(nums) / len(nums)
    return summary


if __name__ == "__main__":
    sample_entries = ["alice: 85", "bob: 92", "charlie: 78"]
    parsed = parse_scores(sample_entries)
    print("Parsed scores:", parsed)

    avg = calculate_weighted_average(parsed, [0.2, 0.5, 0.3])
    print("Weighted average:", avg)

    sample_records = [
        {"category": "math", "score": "90"},
        {"category": "math", "score": "80"},
        {"category": "science", "score": "70"},
    ]
    print("Summary:", summarize_results(sample_records))