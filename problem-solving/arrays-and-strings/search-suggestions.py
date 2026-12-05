"""
Problem:    Search Suggestions (return up to 3 words that start with the query)
Link:       - (similar to LeetCode 1268)
Difficulty: Medium
Pattern:    Sorting + Prefix matching

Time:  O(n log n) for the sort
Space: O(1) extra
"""


def rec(custQ, repo):
    custQ = custQ.lower()
    repo.sort(key=str.lower)
    result = []
    if len(custQ) >= 2:
        for word in repo:
            if word[:len(custQ)].lower == custQ:
                result.append(word)

        if len(result) > 3:
            return result[:3]
        return result
    return result


def rec2(custQ, repo):
    custQ.lower()
    repo.sort(key=str.lower)
    result = []

    for word in repo:
        if word.lower().startswith(custQ):
            result.append(word)

            if len(result) == 3:
                break
    return result


if __name__ == "__main__":
    custQ = "mo"
    repo = ["MOBile", "mouse", "moneypot", "monitor", "mousepad"]
    print(rec(custQ=custQ, repo=repo))
    print(rec2(custQ=custQ, repo=repo))
