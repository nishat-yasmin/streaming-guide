# Author: Nishat Yasmin
# Date: 12/5/2024
# Description: Write a Movie class with 4 data members: title, genre, director,
#              year. Then write a StreamingService class with data members for
#              name and catalog (a dictionary of Movie objects). Finally, write
#              a StreamingGuide class that has a list of StreamingService
#              objects and a method to add to, remove from, and search within
#              that list.

class Movie:
    """Represents a movie with a title, genre, director, and year,
    and includes getters to return those data members (title, genre,
    director, year).
    """

    def __init__(self, title, genre, director, year):
        self._title = title
        self._genre = genre
        self._director = director
        self._year = year

    def get_title(self):
        """Returns the title of the movie."""
        return self._title

    def get_genre(self):
        """Returns the genre of the movie."""
        return self._genre

    def get_director(self):
        """Returns the director of the movie."""
        return self._director

    def get_year(self):
        """Returns the year of the movie."""
        return self._year


class StreamingService:
    """Represents a streaming service with a name and catalog of movies, and
    includes methods to return those data members (name, catalog) and also to
    add/remove movies to/from the catalog.
    """

    def __init__(self, name):
        self._name = name
        self._catalog = {}

    def get_name(self):
        """Returns the name of the streaming service."""
        return self._name

    def get_catalog(self):
        """Returns the streaming service catalog."""
        return self._catalog

    def add_movie(self, movie):
        """Adds tne movie to the catalog."""
        self._catalog[movie.get_title()] = movie

    def delete_movie(self, title):
        """Removes the movie from the catalog."""
        if title in self._catalog:
            del self._catalog[title]


class StreamingGuide:
    """Represents a streaming guide with methods to add and remove streaming
    services to/from the guide and also to search within the guide.
    """

    def __init__(self):
        self._services = []

    def add_streaming_service(self, service):
        """Adds streaming service to the guide."""
        self._services.append(service)

    def delete_streaming_service(self, service_name):
        """Removes streaming service from the guide."""
        self._services = [service for service in self._services
                          if service.get_name() != service_name]

    def who_streams_this_movie(self, movie_title):
        """Searches for the movie in all streaming services and returns either
        a dictionary or, if not found, the value None.
        """

        services_list = []

        for service in self._services:
            catalog = service.get_catalog()
            if movie_title in catalog:
                movie = catalog[movie_title]
                services_list.append(service.get_name())

        if services_list != []:
            return {
                "title": movie_title,
                "year": movie.get_year(),
                "services": services_list
            }
        else:
            return None
