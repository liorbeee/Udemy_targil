# The quiz export: names and points in the same order, and the pass mark.
# The tests also try other values here, so keep these three lines.
names = ["Maria", "John", "Kumar", "Sara", "Sam"]
points = [31, 18, 38, 25, 12]
pass_mark = 20

# Your code below: check the two lists, then print the ranking of everyone who passed.
if not len(names) == len(points):
    print(f"Check the data: {len(names)} names, {len(points)} points")
else:
    x = list(zip(names, points))
    by_score = []
    for i in range(len(x)):
        by_score.append([x[i][1], x[i][0]])
    by_score = sorted(by_score, reverse=True)

    rank = 0
    for i in range(len(by_score)):
        score = by_score[i][0]
        name = by_score[i][1]
        if score >= pass_mark:
            rank += 1
            print(f"{rank}. {name}: {score}")

            #solotion with LAMBDA
            # The quiz export: names and points in the same order, and the pass mark.
# The tests also try other values here, so keep these three lines.
names = ["Maria", "John", "Kumar", "Sara", "Sam"]
points = [31, 18, 38, 25, 12]
pass_mark = 20

# Your code below: check the two lists, then print the ranking of everyone who passed.
if not len(names) == len(points):
    print(f"Check the data: {len(names)} names, {len(points)} points")
else:
    x = sorted(list(zip(names, points)), key=lambda item: item[1], reverse=True)
    rank = 0
    for i in range(len(x)):
        if x[i][1] >= pass_mark:
            rank += 1
            print(f"{rank}. {x[i][0]}: {x[i][1]}")