# Question 6 (Mixed Data – Advanced)
# Create a function get_valid_scores(data)
# Return values where "score" > 70
# Handle:
# Missing "score" (KeyError)
# Non-numeric values (ValueError / TypeError)
def get_valid_scores(data):
    for x in data:
        try:
            if x["score"]>70:
                print(x["name"])
        except KeyError:
            print("this score is empty", x.get("name","unknown"))
        except (ValueError, TypeError):
            print("Invalid score:", x.get("score"))


prod=[
    {"name":"clothes", "score": "a"},
    {"name":"basket", "score": 81},
    {"name":"brush", "score": 42},
    {"name":"towels", "score": 73},
    {"name":"towels"}
    ]

get_valid_scores(prod)


