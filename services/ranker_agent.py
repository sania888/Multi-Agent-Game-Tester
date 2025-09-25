def rank_tes_cases(test_Cases: list[str], top_n: int = 10):
    ranked = sorted(test_Cases, key=lambda x: len(x), reverse=True)[:top_n]
    return ranked
