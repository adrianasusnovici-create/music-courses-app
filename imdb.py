import csv
import random

movies = []
with open('movies.csv') as csvfile:
    reader = csv.DictReader(csvfile) #reads each row as dictionary (key:value)
    for row in reader:
        movies.append(row) #adds each movie dictionary into the movie list

movie = random.choice(movies)

print ("Guess the movie that was made in", movie["year"]," in which the main actor is", movie["actor"], "and has a rating of", movie["rating"], "on imdb")
guess = input ("your guess is:")

if guess.lower() == movie["title"].lower():
    print ("Correct")
else:
    print ("Wrong, it was: ", movie["title"])