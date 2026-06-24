import io, os

def read_data(file_path: str) -> list:
    """
        Reads the data from the specified file and returns it as a list of lines.

    Parameters
    ----------
    file_path : str
        The path to the file to be read.

    Returns
    -------
    data : list
        A list containing the lines of the file.
    """
    try:
        with io.open(file_path, "r") as file:
            next(file)
            data = file.readlines()
        return data 
    except:
        print("File not found")

def convert_data_to_dict(data: list) -> dict: # TUPLES AND DICTIONARY
    """
        Converts the list of movie data into a dictionary.

    Parameters
    ----------
    data : list
        A list containing the lines of movie dataset.

    Returns
    -------
    movies_dict : dict
        The dictionary of the movies, where the keys are the movie names and the values are tuples with movie details.
    """
    movies_dict = {}
    # name,rating,Duration,Year,Genre,Gross_income structure of the dataset
    for line in data:
        parts = line.strip().split(",") # converting each line into its parts (list)
        if len(parts) != 6:
            continue  # ignores that does not have exactly 6 parts
        name, rating, duration, year, genre, gross_income = parts
        movie_tuple = (rating, duration, year, genre, gross_income) # tuple with the movie details
        movies_dict[name] = movie_tuple 
    return movies_dict 

def write_data(file_path: str, entry: str) -> None:
    """
        Appends a new entry to the dataset file.
    
    Parameters
    ----------
    file_path : str
        The path to the file where the entry will be appended.
    entry : str
        The entry to be appended to the file.

    Returns
    -------
    None
    """
    with io.open(file_path, "a") as file: # append mode to not delete/overwrite existing data
        file.write(entry + "\n")
    