"""
TASKS
1. Group reviews by movie and compute average rating
2. Find the highest-rated movie overall
3. List movies with average rating ≥ 8.5
4. For each user, find the movie they rated highest
"""
from typing import Any as any
from collections import defaultdict
reviews: list[dict[str, any]]= [
  {"movie": "Inception",  "user": "alice", "rating": 9},
  {"movie": "Dune",       "user": "bob",   "rating": 8},
  {"movie": "Inception",  "user": "bob",   "rating": 7},
  {"movie": "Interstellar","user":"alice",  "rating": 10},
  {"movie": "Dune",       "user": "charlie","rating": 9},
  {"movie": "Interstellar","user":"charlie","rating": 8},
]

#Task 1: Group reviews by movie and compute average rating
movie_ratings: dict[any, list[any]] = defaultdict(list)
for review in reviews:
    movie_ratings[review["movie"]].append(review["rating"])
avg_ratings: dict[str, float] = {movie: sum(ratings) / len(ratings) for movie, ratings in movie_ratings.items()}


#Task 2: Find the highest-rated movie overall
highest_rated_movie: str = max(avg_ratings, key=avg_ratings.get)


#Task 3: List movies with average rating ≥ 8.5
highly_rated: list[str] = [movie for movie, rating in avg_ratings.items() if rating >= 8.5]


#Task 4: For each user, find the movie they rated highest
user_top_rated = {}
for review in reviews:
    user: str = review["user"]
    if user not in user_top_rated or review["rating"] > user_top_rated[user]["rating"]:
        user_top_rated[user] = review
        
user_fav: dict[str, str] = {user: review["movie"] for user, review in user_top_rated.items()}


#Output results
print(avg_ratings)
print(highest_rated_movie)
print(highly_rated)
print(user_fav)