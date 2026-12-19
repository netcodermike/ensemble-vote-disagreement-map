from collections import Counter
from itertools import combinations

def analyze(data):
    models = data["models"]
    if not isinstance(models,dict) or len(models)<2:
        raise ValueError("Supply at least two models")
    size = len(next(iter(models.values())))
    if not size or any(not isinstance(labels,list) or len(labels)!=size or
                       any(not isinstance(label,str) or not label.strip() for label in labels)
                       for labels in models.values()):
        raise ValueError("Models must have equally sized lists of class labels")
    unanimous = []
    unresolved=[]
    for index, labels in enumerate(zip(*models.values()),start=1):
        if len(set(labels)) == 1:
            unanimous.append(index)
        if Counter(labels).most_common(1)[0][1] <= len(models)/2:
            unresolved.append(index)
    return {"unanimous": unanimous, "cases":size, "no_majority":unresolved, "pairs":[
        {"models":[a,b],"different":sum(left!=right for left,right in zip(models[a],models[b]))}
        for a,b in combinations(models,2)]}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
