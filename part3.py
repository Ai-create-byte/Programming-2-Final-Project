from database import read_data, convert_data_to_dict, write_data
import os, numpy as np

filepath = os.path.join(os.path.dirname(__file__), "movies.txt")

def add_movie(movies_dict: dict, movie_entry: tuple) -> None: # TUPLE AND DICTIONARY
    """
        Adds a new movie entry to the movies dictionary and also writes it to the file.

    Parameters
    ----------
    movies_dict : dict
        The dictionary of the movies.
    movie_entry : tuple
        A tuple containing the movie details in the format (name, rating, duration, year, genre, gross_income).

    Returns
    -------
    None
    """
    name = movie_entry[0]
    movie_dict[name] = movie_entry
    entry_str = ",".join(movie_entry) # converts the movie_entry tuple to a string 
    write_data(filepath, entry_str) # writing the string to the file
    return None

def check_movie_exists(movies_dict: dict, movie_name: str) -> bool:
    """
        Checks if the movie already exists in the movies dictionary.

    Parameters
    ----------
    movies_dict : dict
        The dictionary of the movies.
    movie_name : str
        The name of the movie to check.

    Returns
    -------
    exists : bool
        True if the movie exists, False otherwise.
    """
    if movie_name in movies_dict:
        return True
    return False

def search_movie(movies_dict: dict, movie_name: str) -> None: # TUPLES AND DICTIONARY
    """
        Searches for a movie in the movies dictionary and prints its details if found.

    Parameters
    ----------
    movies_dict : dict
        The dictionary of the movies.
    movie_name : str
        The name of the movie to search for.

    Returns
    -------
    None
    """
    if check_movie_exists(movies_dict, movie_name):
        details = movies_dict[movie_name]
        print(f"Details of '{movie_name}': Rating: {details[0]}, Duration: {details[1]}, Year: {details[2]}, Genre: {details[3]}, Gross Income: {details[4]}")
    else:
        print(f"The movie '{movie_name}' does not exist in the database.")

def get_unique_genres(movies_dict: dict) -> list: # TUPLES AND DICTIONARY
    """
        Gives a sorted list of the unique genres present in the movies dictionary.

    Parameters
    ----------
    movies_dict : dict
        The dictionary of the movies.

    Returns
    -------
    genres_list : list
        A sorted list of unique genres.
    """
    genres_set = set() # creating a set to avoid duplicates, as e.g. Action can be in multiple movies
    for details_tuple in movies_dict.values():
        genres = details_tuple[3]
        genres = genres.split(" ")
        for genre in genres:
            genres_set.add(genre) # just adds unique genres
    return sorted(list(genres_set)) # convert back to list and sort it 

def convert_genre_to_vector(genre_str: str, unique_genres: list) -> np.ndarray: # TUPLES, DICTIONARY AND NUMPY-ARRAY
    """
        Converts the genres of given movie into a binary vector based on the list of unique genres.

    Parameters
    ----------
    genre_str : str
        The genre string of the movie.
    unique_genres : list
        The list of unique genres.
    
    Returns
    -------
    genre_vector : np.ndarray
        An array representing the binary vector of genres.
    """
    genre_vector = np.zeros(len(unique_genres), dtype=np.int8) # creating a zero vector of size of the unique genres
    movie_genres = genre_str.split(" ") # splitting the three genres (for each movie) into a list
    for genre in movie_genres:
        if genre in unique_genres:
            idx = unique_genres.index(genre)
            genre_vector[idx] = 1 # sets in the binary vector the indexes of the genres of that movie to 1
    return genre_vector

def get_rating(recommendations_tuple: tuple) -> float: # TUPLES 
    """
        Gets the rating from the movie details tuple

    Parameters
    ----------
    recommendations_tuple : tuple
        A tuple containing the movie name and its rating.

    Returns
    -------
    rating : float
        The rating of the movie.
    """
    return float(recommendations_tuple[1])

def recommend_movie(movies_dict: dict, movie_name: str) -> list: # TUPLES, DICTIONARY AND NUMPY-ARRAY
    """
        Recommends the user a list of 5 movies based on genre similarity and rating.

    Parameters
    ----------
    movies_dict : dict
        The dictionary of the movies.
    movie_name : str
        The name of the movie to base recommendations on.
    
    Returns
    -------
    recommendations : list
        A list containing the recommended movies.
    """
    all_genres = get_unique_genres(movies_dict) # list of all unique genres in the dataset
    movie_genres = movies_dict[movie_name][3] # genres for the particular movie
    movie_genre_vector = convert_genre_to_vector(movie_genres, all_genres) # converts the genres into its binary vector

    recommendations = []
    shared_genres_vector = np.zeros(len(all_genres), dtype=np.int8) # create vector that represents the shared genres

    for other_movie, details in movies_dict.items():
        if other_movie == movie_name: # should not recommend itself
            continue
        other_movie_genres = details[3]
        other_movie_vector = convert_genre_to_vector(other_movie_genres, all_genres)
        shared_genres_vector = movie_genre_vector * other_movie_vector # multiplication of 1s and 0s, gives only 1s where both have the same genre
        similarity_score = np.sum(shared_genres_vector) # counts the number of shared genres
        if similarity_score > 2: # the movies should share 3 genres
            recommendations.append((other_movie, float(details[0]))) # recommendation list by genre
        
    recommendations.sort(key=get_rating, reverse=True) # sorting the recommendation list by rating
    return recommendations[:5] # returning the 5 best recommendations
    
def duration_stats(movies_dict: dict) -> None: # TUPLES AND DICTIONARY
    """
        Gives the user statistics about movie durations (average, longest, shortest)

    Parameters
    ----------
    movies_dict : dict
        The dictionary of the movies.

    Returns
    -------
    None
    """
    max_duration = -1 # max_start element
    longest_movie = ""
    shortest_movie = ""
    min_duration = 500 # assuming the fact that no movie is longer than 500min
    sum_duration = 0
    for movie, details in movies_dict.items():
        duration = int(details[1])
        if duration > max_duration: # checking for the maximum duration
            max_duration = duration
            longest_movie = movie
        if duration < min_duration: # checking for the minimum duration
            min_duration = duration
            shortest_movie = movie
        sum_duration += duration
    average_duration = sum_duration / len(movies_dict)
    print(f"The average movie duration is {average_duration:.2f} minutes.")
    print(f"The longest movie is '{longest_movie}' with a duration of {max_duration} minutes.")
    print(f"The shortest movie is '{shortest_movie}' with a duration of {min_duration} minutes. \n")



def main() -> None:
    print("Welcome to the Movie Database! \n")
    print("Loading the data from the file ... \n")
    data = read_data(filepath) # reading the data from the file
    movies_dict = convert_data_to_dict(data) # converting the data into a dictionary

    
    while True:
        print("What would you like to do?") # Main menu for the user
        user_input = input("Add a movie [1], Search a movie [2], Recommend me a movie [3], Movie duration statistics [4], Quit [q] : ")
        match user_input:
            case "1":
                movie = input("Give me a Movie in this format: Name, Rating, Duration, Year, Genre, Gross_income")
                try:
                    movie_list = movie.strip().split(",")
                    movie_tuple = tuple(movie_list)
                    if len(movie_tuple) != 6:
                        print("Invalid format. Please try again.")
                        continue
                    movie_name = movie_tuple[0]
                    if check_movie_exists(movies_dict, movie_name):
                        print(f"The movie '{movie_name}' already exists in the database.")
                        continue
                    else:
                        add_movie(movies_dict, movie_tuple)
                except ValueError:
                    print("Invalid Input")

            case "2":
                movie_name = input("Enter the name of the movie you want to search for: ")
                try:
                    search_movie(movies_dict, movie_name)
                except ValueError:
                    print("Invalid Input")

            case "3":
                movie_name = input("Enter a movie you like: ")
                try:
                    if not check_movie_exists(movies_dict, movie_name):
                        print(f"The movie '{movie_name}' does not exist in the database.")
                        continue
                    else:
                        recommendations = recommend_movie(movies_dict, movie_name)
                        print(f"You should watch: {recommendations}")
                except ValueError:
                    print("Invalid Input")

            case "4":
                 duration_stats(movies_dict)   

            case "q":
                break

if __name__ == "__main__":
    main()
    