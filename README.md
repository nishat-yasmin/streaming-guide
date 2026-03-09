# Streaming Guide (Python)

A Python program that models a simple streaming-service ecosystem using object-oriented programming. The program represents movies, streaming services, and a central guide that can determine which services offer a particular movie.

The implementation consists of three classes:

- **Movie** — represents a single movie with attributes such as title, genre, director, and year  
- **StreamingService** — represents a streaming platform and maintains a catalog of available movies  
- **StreamingGuide** — maintains a list of streaming services and allows users to search across them to find where a movie is available

The program demonstrates how objects can interact through nested data structures. Each `StreamingService` contains a dictionary of `Movie` objects, and the `StreamingGuide` maintains a list of `StreamingService` objects that it can search.

## Why I'm Including This Project

I’m including this project in my portfolio because it demonstrates foundational concepts in object-oriented programming:

- designing and implementing **classes and objects**
- using **encapsulation with private data members**
- organizing data using **dictionaries and lists**
- implementing methods that operate across **nested object relationships**
- structuring a program using clear class responsibilities

Although this was one of my earliest Python projects, it helped establish my understanding of how object-oriented design can model real-world systems.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)

## Features

The program provides functionality to manage streaming services and search their movie catalogs.

### Movie Class

Represents a movie with the following attributes:

- title  
- genre  
- director  
- year  

Includes getter methods for each attribute.

### StreamingService Class

Represents a streaming platform with:

- a **name**
- a **catalog** (a dictionary of `Movie` objects)

Supported operations:

- add a movie to the catalog
- remove a movie from the catalog

### StreamingGuide Class

Maintains a list of streaming services and allows users to search across them.

Supported operations:

- add a streaming service
- remove a streaming service
- search for a movie and return the services where it is available

If a movie is found, the search method returns a dictionary containing:

- the movie title
- the release year
- the list of streaming services offering the movie

If the movie is not found on any service, the method returns `None`.

## Example Usage

```python
movie_1 = Movie('The Seventh Seal', 'comedy', 'Ingmar Bergman', 1957)
movie_2 = Movie('Home Alone', 'tragedy', 'Chris Columbus', 1990)

stream_serv_1 = StreamingService('Netflick')
stream_serv_1.add_movie(movie_2)

stream_guide = StreamingGuide()
stream_guide.add_streaming_service(stream_serv_1)

result = stream_guide.who_streams_this_movie('Home Alone')
print(result)
```

## Example output:
```
{
  'title': 'Home Alone',
  'year': 1990,
  'services': ['Netflick']
}
```
## Project Structure
```
streaming-guide/
├── StreamingGuide.py 
└── README.md
```