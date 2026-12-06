
# Cricket Scorecard

# Tuple of 11 fictional team players
team_players = (
    "Arjun Patel",
    "Rahul Sharma",
    "Vikram Singh",
    "Karan Mehta",
    "Rohan Desai",
    "Amit Shah",
    "Nikhil Joshi",
    "Dev Malhotra",
    "Yash Verma",
    "Manav Trivedi",
    "Jay Thakkar"
)

# Runs scored by each player
team_runs = (
    45, 78, 23, 91, 56, 12, 67, 34, 8, 19, 5
)

# Print 2 openers
print("Openers:")
print(team_players[0:2])

# Print middle order (positions 3 to 7)
print("\nMiddle Order:")
print(team_players[2:7])

# Print last 3 players
print("\nLast 3 Players:")
print(team_players[-3:])

# Print captain
print("\nCaptain:")
print(team_players[0])

# Print last player
print("\nLast Player:")
print(team_players[-1])

# Find highest score using a for loop
highest = team_runs[0]

for runs in team_runs:
    if runs > highest:
        highest = runs

# Find top scorer
top_index = team_runs.index(highest)
top_scorer = team_players[top_index]

print("\nHighest Score:", highest)
print("Top Scorer:", top_scorer)

# Tuple of 3 reserve players
reserves = (
    "Harsh Patel",
    "Dhruv Shah",
    "Meet Joshi"
)

# Join players and reserves using +
full_squad = team_players + reserves

# Print full squad size
print("\nTotal Squad Size:", len(full_squad))

# Print all squad members
print("\nFull Squad:")

for player in full_squad:
    print(player)
