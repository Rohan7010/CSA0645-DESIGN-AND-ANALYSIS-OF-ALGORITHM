def string_matching(words):
    res = []
    for i, w1 in enumerate(words):
        for j, w2 in enumerate(words):
            if i!= j and w1 in w2:
                res.append(w1)
                break
    return res

print(string_matching(["mass","as","hero","superhero"]))
print(string_matching(["leetcode","et","code"])) 
print(string_matching(["blue","green","bu"])) 