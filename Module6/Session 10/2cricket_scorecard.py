team = ("Purvang Baraiya",
        "Tanish Bamania",
        "Jaydev Bamania",
        "Parixit Jethwa",
        "Mahipal Charania",
        "Ronak Bamania",
        "Harshil Bamania",
        "Dalshik Solanki",
        "Chirag Goswami",
        "Jaypurv Solanki",
        "Aryan Khan")
team_run = (100,50,80,90,70,60,30,40,55,65,88)
print("Openers Players:")
print(team[0:2])
print("Middle Players:")
print(team[3:7])
print("Last Players:")
print(team[-3:])
print("Captain:")
print(team[0])
print("Last Player:")
print(team[-1])

highest = team_run[0]
print("\nHighest score:")
for i in team_run:
    if i > highest:
        highest = i

top_index = team_run.index(highest)
top_scorer = team[top_index]

print("\nHighest Score:",highest)
print("Top Scorer:",top_scorer)
    

