#I attempted basic level
# Movie Collection Manager
#Terminal Results
#Inputs: Rush Hour, 1998, "Action, Comedy", 7.0
#        Paddington 2, 2017, "Comedy,  Family ", 7.8
#
#   Your Movie Collection
#   ---------------------------------------------------
#   Inception           2010   Sci-Fi / Thriller    8.8
#   The Shawshank Red.  1994   Drama                9.3
#   The Godfather       1972   Crime / Drama        9.2
#   Schindler's List    1993   Drama / History      8.9
#   Spirited Away       2001   Animation / Fantasy  8.6
#
#   --- New Movie 1 ---
#   Title: Rush Hour
#   Year: 1998
#   Genres (separate with commas): Action, Comedy
#   Rating: 7.0
#
#   --- New Movie 2 ---
#   Title: Paddington 2
#   Year: 2017
#   Genres (separate with commas): Comedy,  Family
#   Rating: 7.8
#
#   All Movies Sorted by Year
#   ---------------------------------------------------
#   The Godfather       1972   Crime / Drama        9.2
#   Schindler's List    1993   Drama / History      8.9
#   The Shawshank Red.  1994   Drama                9.3
#   Rush Hour           1998   Action / Comedy      7.0
#   Spirited Away       2001   Animation / Fantasy  8.6
#   Inception           2010   Sci-Fi / Thriller    8.8
#   Paddington 2        2017   Comedy / Family      7.8
#
#   Top 3 Rated Movies
#   ---------------------------------------------------
#   The Shawshank Red.  1994   Drama                9.3
#   The Godfather       1972   Crime / Drama        9.2
#   Schindler's List    1993   Drama / History      8.9
#
#   Collection average rating: 8.51
#
#Test 1 - Pre-loaded collection: all five movies shown, genres joined
#   with " / ", columns aligned.
#Test 2 - "Action, Comedy" was stored as ['Action', 'Comedy'] (two separate
#   strings, spaces removed). "Comedy,  Family " became ['Comedy', 'Family'].
#Test 3 - Sorted by year: oldest (1972) first, newest (2017) last.
#Test 4 - find_top_rated(movies, 3) on 7 movies returned only 3, highest
#   rating first (9.3, 9.2, 8.9).
#Test 5 - get_average_rating() on 7 movies: hand calculation
#   8.8 + 9.3 + 9.2 + 8.9 + 8.6 + 7.0 + 7.8 = 59.6, and 59.6 / 7 = 8.514,
#   which rounds to 8.51. Matches. get_average_rating([]) returned 0.0.
# -----------------------------------------------------------------------

#Function 1: build and return one movie dictionary
def create_movie(title, year, genres, rating):
    movie = {
        "title": title,
        "year": year,
        "genres": genres,
        "rating": rating
    }
    return movie


#Function 2: print a heading and an aligned table of movies
def display_movies(movies, heading):
    print()
    print(heading)
    print("-" * 51)
    if len(movies) == 0:
        print("No movies in this collection.")
    for movie in movies:
        title = movie["title"]
        #shorten long titles so the columns stay lined up
        if len(title) > 18:
            title = title[:17] + "."
        genre_text = " / ".join(movie["genres"])
        print(f"{title:<20}{movie['year']:<7}{genre_text:<21}{movie['rating']:.1f}")


#Function 3: return the n highest-rated movies without changing the original list
def find_top_rated(movies, n):
    sorted_movies = sorted(movies, key=lambda movie: movie["rating"], reverse=True)
    return sorted_movies[:n]


#Function 4: return the average rating, rounded to two decimal places
def get_average_rating(movies):
    if len(movies) == 0:
        return 0.0
    total_rating = 0
    for movie in movies:
        total_rating = total_rating + movie["rating"]
    return round(total_rating / len(movies), 2)


#Main section

#Step 1: the five-movie starter list
movies = [
    {"title": "Inception", "year": 2010, "genres": ["Sci-Fi", "Thriller"], "rating": 8.8},
    {"title": "The Shawshank Redemption", "year": 1994, "genres": ["Drama"], "rating": 9.3},
    {"title": "The Godfather", "year": 1972, "genres": ["Crime", "Drama"], "rating": 9.2},
    {"title": "Schindler's List", "year": 1993, "genres": ["Drama", "History"], "rating": 8.9},
    {"title": "Spirited Away", "year": 2001, "genres": ["Animation", "Fantasy"], "rating": 8.6}
]

#Step 2: show the collection as loaded
display_movies(movies, "Your Movie Collection")

#Step 3: ask the user for two new movies and add them to the list
for movie_number in range(1, 3):
    print()
    print(f"--- New Movie {movie_number} ---")
    title = input("Title: ").strip()
    year = int(input("Year: "))
    genre_input = input("Genres (separate with commas): ")
    genres = []
    for genre in genre_input.split(","):
        genres.append(genre.strip())
    rating = float(input("Rating: "))

    new_movie = create_movie(title, year, genres, rating)
    #update the rating so it is stored with one decimal place
    new_movie["rating"] = round(new_movie["rating"], 1)
    movies.append(new_movie)

#Step 4: sort the collection by year, oldest first, and show it
movies.sort(key=lambda movie: movie["year"])
display_movies(movies, "All Movies Sorted by Year")

#Step 5: show the three highest-rated movies
top_movies = find_top_rated(movies, 3)
display_movies(top_movies, "Top 3 Rated Movies")

#Step 6: show the average rating
average_rating = get_average_rating(movies)
print()
print(f"Collection average rating: {average_rating:.2f}")
