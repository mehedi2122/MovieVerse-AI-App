import requests

API_KEY = "7aede9ce1c846332183adb8af3e76568"


def search_movie(query):

    url = (
        "https://api.themoviedb.org/3/search/movie"
    )

    params = {
        "api_key": API_KEY,
        "query": query
    }

    response = requests.get(
        url,
        params=params
    )

    if response.status_code != 200:
        return None

    results = response.json().get(
        "results",
        []
    )

    if len(results) == 0:
        return None

    return results[0]

def get_movie_trailer(movie_id):

    url = (
        f"https://api.themoviedb.org/3/movie/{movie_id}/videos"
    )

    params = {
        "api_key": API_KEY
    }

    response = requests.get(
        url,
        params=params
    )

    if response.status_code != 200:
        return None

    videos = response.json().get(
        "results",
        []
    )

    for video in videos:

        if (
            video.get("site") == "YouTube"
            and video.get("type") == "Trailer"
        ):

            return (
                f"https://www.youtube.com/watch?v={video['key']}"
            )

    return None

def get_similar_movies(movie_id):

    url = (
        f"https://api.themoviedb.org/3/movie/{movie_id}/similar"
    )

    params = {
        "api_key": API_KEY
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code != 200:

            print(
                "TMDB Error:",
                response.status_code
            )

            return []

        data = response.json()

        return data.get(
            "results",
            []
        )[:10]

    except Exception as e:

        print(
            "Similar Movies Error:",
            e
        )

        return []