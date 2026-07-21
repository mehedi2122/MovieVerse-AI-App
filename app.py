import streamlit as st
import pandas as pd
import os
import sys
from scripts.recommender import hybrid_recommendation
from scripts.tmdb_search import search_movie
from scripts.history import (
    save_search,
    get_history
)
from scripts.favorites import (
    add_favorite,
    get_favorites
)
from scripts.watchlist import (
    add_watchlist,
    get_watchlist
)
from scripts.seen import (
    mark_seen,
    get_seen_movies
)
from scripts.tmdb_search import (
    search_movie,
    get_similar_movies,
    get_movie_trailer
)
# ---------------------------------
# Base Paths
# ---------------------------------

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

sys.path.append(
    os.path.join(
        BASE_DIR,
        "scripts"
    )
)

from auth import register_user, login_user

DATA_PATH = os.path.join(
    BASE_DIR,
    "data"
)

# ---------------------------------
# Load Data
# ---------------------------------

movies = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "movies_with_metadata.csv"
    )
)

movies_master = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "movies_master.csv"
    )
)

# ---------------------------------
# Trending Movies
# ---------------------------------

tmdb_movies = movies_master[
    movies_master["poster_path"].notna()
].copy()

tmdb_movies = (
    tmdb_movies
    .drop_duplicates(subset=["title"])
    .tail(10)
)

# ---------------------------------
# Popular Movies
# ---------------------------------

popular_display = movies_master[
    movies_master["poster_path"].notna()
].copy()

popular_display = (
    popular_display
    .sort_values(
        by="vote_average",
        ascending=False
    )
    .drop_duplicates(
        subset=["title"]
    )
    .head(10)
)

# ---------------------------------
# Session
# ---------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = None
if "role" not in st.session_state:

    st.session_state.role = "user"
if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = None
# ---------------------------------
# Config
# ---------------------------------

st.set_page_config(
    page_title="MovieVerse AI",
    page_icon="🎬",
    layout="wide"
)

# ---------------------------------
# CSS
# ---------------------------------
st.markdown("""
<style>

/* Main App */
.stApp{
    background:#0b1020;
    color:white;
}

/* Hide default Streamlit menu */
#MainMenu,
footer,
header{
    visibility:hidden;
}

/* Navbar */
.navbar{
    background:#032541;
    padding:15px 40px;
    border-radius:12px;
    margin-bottom:20px;
}

.navbar-title{
    color:white;
    font-size:30px;
    font-weight:800;
}

/* Hero Banner */
.hero{
    background: linear-gradient(
        rgba(3,37,65,0.7),
        rgba(3,37,65,0.7)
    ),
    url("https://images.unsplash.com/photo-1440404653325-ab127d49abc1");

    background-size:cover;
    background-position:center;

    color:white;

    padding:80px 50px;

    border-radius:20px;

    margin-bottom:30px;
}

.hero h1{
    font-size:64px;
    font-weight:900;
    margin-bottom:5px;
}

.hero h2{
    font-size:32px;
    font-weight:600;
}

/* Section Titles */
.section-title{
    font-size:34px;
    font-weight:700;
    color:white;
    margin:20px 0;
}

/* Cards */
.movie-card{
    background:white;
    padding:10px;
    border-radius:15px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.1);
}

.movie-title{
    text-align:center;
    font-weight:700;
    min-height:50px;
    width:100%;
    margin:10px auto;
}

.rating{
    text-align:center;
    color:#f59e0b;
    font-weight:700;
    width:100%;
}


/* Posters */
[data-testid="stImage"] img{
    border-radius:15px;
    transition:0.3s;
}

[data-testid="stImage"] img:hover{
    transform:scale(1.05);
}

/* Search Box */
.stTextInput input{
    border-radius:40px !important;
    padding:15px !important;
    border:2px solid black !important;
    font-size:18px !important;
}
div[role="radiogroup"]{
    display:flex;
    gap:20px;
}

div[role="radiogroup"] label{
    background:#1e293b;
    padding:10px 20px;
    border-radius:30px;
    color:white !important;
}
.movie-card{
    background:#111827;
    border-radius:15px;
    padding:10px;
    color:white;
}
.hero{
    background:
    linear-gradient(
        rgba(3,37,65,.75),
        rgba(3,37,65,.75)
    ),
    url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba");

    background-size:cover;
    background-position:center;

    padding:100px 60px;
    border-radius:20px;

    color:white;
    text-align:left;
}

.hero h1{
    font-size:72px;
    font-weight:900;
    margin-bottom:10px;
}

.hero h2{
    font-size:32px;
    font-weight:600;
    margin-bottom:10px;
}

.hero p{
    font-size:18px;
    opacity:.9;
}
[data-testid="stImage"] img{
    height: 300px !important;
    object-fit: cover !important;
    width: 100% !important;

    border-radius: 20px !important;
}
.stTextInput input{
    height:55px !important;
    border-radius:8px !important;
    font-size:16px !important;
}

.stButton button{
    height:50px !important;
    border-radius:8px !important;
    background:#5c9cad !important;
    color:white !important;
    font-size:18px !important;
    font-weight:600 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# Navigation
# ---------------------------------
if "menu" not in st.session_state:
    st.session_state.menu = "Home"
if st.session_state.logged_in:

    if st.session_state.role == "admin":

        menu_options = [
            "Dashboard",
            "Admin",
            "Logout"
        ]

    else:

        menu_options = [
            "Dashboard",
            "Logout"
        ]
else:

  menu_options = [

       "Home",

       "Login",

       "Register"

    ]
default_index = 0

if (
    st.session_state.menu
    in menu_options
):
    default_index = menu_options.index(
        st.session_state.menu

    )

with st.container():

    if not st.session_state.logged_in:

        col1, col2, col3, col4 = st.columns([8,1,1,1])
        with col1:
            st.markdown("""
            <h1 style="
            color:#01b4e4;
            font-size:52px;
            font-weight:900;
            margin:0;">
            🎬 MOVIEVERSE AI
            </h1>
            """,
            unsafe_allow_html=True)
        

        with col2:
            if st.button("Home", key="guest_home"):

                st.session_state.menu = "Home"

                st.session_state.selected_movie = None

                if "search_query" in st.session_state:
                    st.session_state.search_query = ""

                st.rerun()

        with col3:
            if st.button("Login", key="guest_login"):
                st.session_state.menu = "Login"
                st.rerun()

        with col4:
            if st.button("Register", key="guest_register"):
                st.session_state.menu = "Register"
                st.rerun()

    elif st.session_state.role == "admin":

        col1, col2, col3, col4 = st.columns([8,1,1,1])

        with col1:
            st.markdown("""
            <div style="
            font-size:42px;
            font-weight:900;
            color:#01b4e4;">
            🎬 MOVIEVERSE AI
            </div>
            """, unsafe_allow_html=True)

        with col2:
            if st.button("Dashboard", key="admin_dash"):
                st.session_state.menu = "Dashboard"
                st.rerun()

        with col3:
            if st.button("Admin", key="admin_panel"):
                st.session_state.menu = "Admin"
                st.rerun()

        with col4:
            if st.button("Logout", key="admin_logout"):
                st.session_state.menu = "Logout"
                st.rerun()

    else:

        col1, col2, col3 = st.columns([9,1,1])

        with col1:
            st.markdown("""
            <div style="
            font-size:42px;
            font-weight:900;
            color:#01b4e4;">
            🎬 MOVIEVERSE AI
            </div>
            """, unsafe_allow_html=True)

        with col2:
            if st.button("Dashboard", key="user_dash"):
                st.session_state.menu = "Dashboard"
                st.rerun()

        with col3:
            if st.button("Logout", key="user_logout"):
                st.session_state.menu = "Logout"
                st.rerun()

menu = st.session_state.menu

# ==================================================
# HOME
# ==================================================

if menu == "Home":

# ---------------------------------
# Hero Banner
# ---------------------------------

    st.markdown("""
    <div class="hero">
        <h1>Welcome.</h1>
        <h2>Millions of movies, TV shows and people to discover.</h2>
    </div>
    """, unsafe_allow_html=True)
# ---------------------------------
# Search
# ---------------------------------
# ---------------------------------
# Search
# ---------------------------------

    st.markdown(
        "<div class='section-title'>🔍 Search Movies</div>",
        unsafe_allow_html=True
    )

    search_query = st.text_input(
        "",
        placeholder="Search for a movie, TV show, person...",
        key="search_query"
    )

    movie = None

    if search_query:

        movie = search_movie(
            search_query
        )

    elif st.session_state.selected_movie:

        movie = search_movie(
            st.session_state.selected_movie
        )

    if movie:

        st.write(
            "Movie Found:",
            movie["title"]
        )

        if st.session_state.logged_in:

            save_search(
                st.session_state.user_email,
                movie["title"]
            )

        col1, col2 = st.columns([1, 2])

        with col1:

            if movie.get(
                "poster_path"
            ):

                st.image(
                    "https://image.tmdb.org/t/p/w500"
                    + movie["poster_path"],
                    use_container_width=True
                )

        with col2:

            st.subheader(
                movie["title"]
            )

            st.write(
                f"⭐ Rating: {movie.get('vote_average', 'N/A')}"
            )

            st.write(
                f"📅 Release Date: {movie.get('release_date', 'N/A')}"
            )

            st.write(
                "📝 Overview"
            )

            st.write(
                movie.get(
                    "overview",
                    "No overview available."
                )
            )

    else:

        if search_query:

            st.warning(
                "Movie not found."
            )

    st.markdown("---")
     
    # ---------------------------------
    # Trending Movies
    # ---------------------------------

    st.markdown(
        "<div class='section-title'>🔥 Trending Movies</div>",
        unsafe_allow_html=True
    )

    cols = st.columns(5)

    for idx, (_, row) in enumerate(
        tmdb_movies.iterrows()
    ):

        with cols[idx % 5]:

            poster_url = (
                "https://image.tmdb.org/t/p/w500"
                + str(row["poster_path"])
            )

            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)

            st.image(
                poster_url,
                use_container_width=True
            )
            if st.button(
                "View Details",
                key=f"trend_{idx}"
            ):
                st.session_state.selected_movie = row["title"]
                st.rerun()  
            st.markdown(
                f"<div class='movie-title'>{row['title']}</div>",
                unsafe_allow_html=True
            )

            st.markdown(
                f"<div class='rating'>⭐ {row['vote_average']}</div>",
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

            if pd.notna(row["release_date"]):

                st.caption(
                    f"📅 {row['release_date']}"
                )

    st.markdown("---")

    # ---------------------------------
    # Popular Movies
    # ---------------------------------

    st.markdown(
        "<div class='section-title'>⭐ Popular Movies</div>",
        unsafe_allow_html=True
    )
    cols = st.columns(5)

    for idx, (_, row) in enumerate(
        popular_display.iterrows()
    ):

        with cols[idx % 5]:

            poster_url = (
                "https://image.tmdb.org/t/p/w500"
                + str(row["poster_path"])
            )

            st.image(
                poster_url,
                use_container_width=True
            )
            if st.button(
                "View Details",
                key=f"pop_{idx}"
            ):
                st.session_state.selected_movie = row["title"]
                st.rerun()
            st.markdown(
                f"""
                <div class='movie-title'>
                {row['title']}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class='rating'>
                ⭐ {round(float(row['vote_average']),1)}
                </div>
                """,
                unsafe_allow_html=True
            )

            if pd.notna(row["release_date"]):

                st.caption(
                    f"📅 {row['release_date']}"
                )

    st.markdown("---")

    st.markdown("---")

    st.markdown("""
    <div class="why-section">

    <h1>Why Join MovieVerse AI?</h1>

    <p>
    Discover movies smarter with AI powered recommendations,
    personal watchlists and community driven insights.
    </p>

    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        ### 🎯 Smart Recommendations
        Get AI-powered movie suggestions based on your interests.
        """)

    with col2:
        st.markdown("""
        ### ❤️ Personal Favorites
        Save favorite movies and track them anytime.
        """)

    with col3:
        st.markdown("""
        ### 📋 Watchlist Manager
        Create and manage your personal watchlist.
        """)

    with col4:
        st.markdown("""
        ### ⭐ Rating System
        Rate movies and improve recommendation accuracy.
        """)

    st.markdown("---")

    st.markdown("""
    ### 🚀 Join the MovieVerse Community

    ✅ Discover trending movies instantly

    ✅ Get personalized recommendations

    ✅ Save favorites and watchlists

    ✅ Track movie history and ratings

    ✅ Explore similar movies with AI assistance
    """)
#logout
elif menu == "Logout":

    st.session_state.logged_in = False

    st.session_state.role = "user"

    st.session_state.menu = "Home"

    if "user_email" in st.session_state:
        del st.session_state.user_email

    st.rerun()
# ==================================================
# DASHBOARD
# ==================================================
elif menu == "Dashboard":

    st.markdown(f"""
    <div style="
    background:linear-gradient(135deg,#032541,#01b4e4);
    padding:25px;
    border-radius:20px;
    margin-bottom:20px;
    ">

    <h2 style="margin:0;color:white;">
    👋 Welcome Back
    </h2>

    <p style="margin:5px 0 0 0;color:white;">
    {st.session_state.user_email}
    </p>

    </div>
    """, unsafe_allow_html=True)
    seen_movies = get_seen_movies(
        st.session_state.user_email
    )

    watchlist = get_watchlist(
        st.session_state.user_email
    )

    favorites = get_favorites(
        st.session_state.user_email
    )
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div style="
        background:#111827;
        padding:25px;
        border-radius:18px;
        text-align:center;
        border:1px solid #1f2937;
        ">
            <h1 style="color:#01b4e4;margin:0;">🎬</h1>
            <h2 style="margin:5px 0;">{len(seen_movies)}</h2>
            <p style="color:#9ca3af;">Movies Rated</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="
        background:#111827;
        padding:25px;
        border-radius:18px;
        text-align:center;
        border:1px solid #1f2937;
        ">
            <h1 style="color:#f59e0b;margin:0;">📋</h1>
            <h2 style="margin:5px 0;">{len(watchlist)}</h2>
            <p style="color:#9ca3af;">Watchlist</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="
        background:#111827;
        padding:25px;
        border-radius:18px;
        text-align:center;
        border:1px solid #1f2937;
        ">
            <h1 style="color:#ef4444;margin:0;">❤️</h1>
            <h2 style="margin:5px 0;">{len(favorites)}</h2>
            <p style="color:#9ca3af;">Favorites</p>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("""
    <div style="
    background:#111827;
    padding:20px;
    border-radius:18px;
    margin-top:20px;
    margin-bottom:20px;
    border:1px solid #1f2937;
    ">
    <h2 style="margin:0;color:#01b4e4;">
    🎯 Recommended For You
    </h2>

    <p style="color:#9ca3af;">
    Based on your favorite movies and watch history
    </p>

    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    recommended_movies = []

    favorites = get_favorites(
        st.session_state.user_email
    )

    for fav_movie in favorites:

        fav = search_movie(fav_movie)

        if fav:

            sims = get_similar_movies(
                fav["id"]
            )

            recommended_movies.extend(sims)
    unique_movies = {}

    for movie_rec in recommended_movies:

        title = movie_rec.get("title")

        if title:
            unique_movies[title] = movie_rec

    recommended_movies = list(
        unique_movies.values()
    )
    if recommended_movies:

        cols = st.columns(5)

        for idx, rec_movie in enumerate(
            recommended_movies[:10]
        ):

            with cols[idx % 5]:

                if rec_movie.get("poster_path"):

                    st.image(
                        "https://image.tmdb.org/t/p/w500"
                        + rec_movie["poster_path"],
                        use_container_width=True
                    )

                st.markdown(
                    rec_movie["title"]
                )

    else:

        st.info(
            "Add favorite movies to get recommendations."
        )
    st.subheader(
        "🔍 Search Movies"
    )

    search_query = st.text_input(
        "Enter Movie Name",
        key="dashboard_search"
    )

    if search_query:

        movie = search_movie(
            search_query
        )

        if movie:
            save_search(
                st.session_state.user_email,
                movie["title"]
            )
            col1, col2 = st.columns([1, 2])

            with col1:

                if movie.get("poster_path"):

                    st.image(
                        "https://image.tmdb.org/t/p/w500"
                        + movie["poster_path"],
                        use_container_width=True
                    )

            with col2:

                st.subheader(
                    movie["title"]
                )

                st.write(
                    f"⭐ Rating: {movie.get('vote_average', 'N/A')}"
                )

                st.write(
                    f"📅 Release Date: {movie.get('release_date', 'N/A')}"
                )

                st.write(
                    movie.get(
                        "overview",
                        "No overview available."
                    )
                )

                trailer_url = get_movie_trailer(
                    movie["id"]
                )

                if trailer_url:

                    st.link_button(
                        "▶ Watch Official Trailer",
                        trailer_url
                    )

                st.markdown("---")

            rating = st.slider(
                                "⭐ Your Rating",
                                1,
                                5,
                                3,
                                key=f"rating_{movie['id']}"
                            )
            c1, c2, c3 = st.columns(3)

            with c1:

                if st.button(
                    "✅ Seen",
                    key=f"seen_{movie['id']}"
                ):

                    mark_seen(
                        st.session_state.user_email,
                        movie["title"],
                        rating
                    )

                    st.success(
                        "Movie marked as seen."
                    )

            with c2:

                if st.button(
                    "❤️ Favorite",
                    key=f"fav_{movie['id']}"
                ):

                    add_favorite(
                        st.session_state.user_email,
                        movie["title"]
                    )

                    st.success(
                        "Added to Favorites"
                    )

            with c3:

                if st.button(
                    "📋 Watchlist",
                    key=f"watch_{movie['id']}"
                ):

                    add_watchlist(
                        st.session_state.user_email,
                        movie["title"]
                    )

                    st.success(
                        "Added to Watchlist"
                    )            
            st.markdown("---")
        with st.expander(
            "🎬 Similar Movies",
            expanded=True
        ):
            similar_movies = hybrid_recommendation(
                movie["title"],
                user_id=1,
                n=10
            )
            if (
                not similar_movies.empty
                and "score" in similar_movies.columns
            ):
                similar_movies = similar_movies[
                    similar_movies["score"] >= 0.50
                ]
            if not similar_movies.empty:

                cols = st.columns(5)

                for idx, (_, sim) in enumerate(
                    similar_movies.iterrows()
                ):

                    clean_title = (
                        sim["title"]
                        .split("(")[0]
                        .strip()
                    )

                    tmdb_movie = search_movie(
                        clean_title
)

                    with cols[idx % 5]:

                        if (
                            tmdb_movie
                            and tmdb_movie.get(
                                "poster_path"
                            )
                        ):

                            st.image(
                                "https://image.tmdb.org/t/p/w500"
                                + tmdb_movie["poster_path"],
                                use_container_width=True
                            )

                        st.markdown(
                            f"""
                            <div class='movie-title'>
                            {sim['title']}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"""
                            <div class='rating'>
                            Similarity Score:
                            {sim['score']}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        if st.button(
                            "View Details",
                            key=f"sim_{idx}"
                        ):

                            st.session_state.selected_movie = (
                                sim["title"]
                            )

                            st.rerun()

            else:

                st.info(
                    "No similar movies found."
                )
    

    tab1, tab2, tab3 = st.tabs([
        "❤️ Favorites",
        "📋 Watchlist",
        "✅ Seen Movies"
    ])

    with tab1:

        favorites = get_favorites(
            st.session_state.user_email
        )

        if favorites:

            cols = st.columns(5)

            for idx, movie_name in enumerate(favorites):

                movie = search_movie(movie_name)

                if movie:

                    with cols[idx % 5]:

                        if movie.get("poster_path"):

                            st.image(
                                "https://image.tmdb.org/t/p/w500"
                                + movie["poster_path"],
                                use_container_width=True
                            )

                        st.markdown(
                            f"""
                            <div class='movie-title'>
                            {movie['title']}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"""
                            <div class='rating'>
                            ⭐ {movie.get('vote_average','N/A')}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
        else:

            st.info(
                "No favorites yet."
            )

    with tab2:

        watchlist = get_watchlist(
            st.session_state.user_email
        )

        if watchlist:

            cols = st.columns(5)

            for idx, movie_name in enumerate(watchlist):

                movie = search_movie(movie_name)

                if movie:

                    with cols[idx % 5]:

                        if movie.get("poster_path"):

                            st.image(
                                "https://image.tmdb.org/t/p/w500"
                                + movie["poster_path"],
                                use_container_width=True
                            )

                        st.markdown(
                            f"""
                            <div class='movie-title'>
                            {movie['title']}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"""
                            <div class='rating'>
                            ⭐ {movie.get('vote_average','N/A')}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
        else:

            st.info(
                "Watchlist is empty."
            )

    with tab3:

        seen_movies = get_seen_movies(
            st.session_state.user_email
        )

        if len(seen_movies) > 0:

            for _, row in seen_movies.iterrows():

                st.write(
                    f"🎬 {row['movie']} | ⭐ {row['rating']}/5"
                )

        else:

            st.info(
                "No seen movies yet."
            )    
    st.subheader(
        "🕒 Recent Activity"
    )

    history = get_history(
        st.session_state.user_email
    )
    if history:
   
        unique_history = []

        for item in reversed(history):

            if item not in unique_history:

                unique_history.append(item)
            
        for item in unique_history:
            
            st.write(
                "🎬",
                item
           )
            
    else:  
             
        st.info(
            "No activity yet."
    )
    st.markdown("---")
# ==================================================
# ADMIN PANEL
# ==================================================

elif menu == "Admin":

    st.header(
        "👨‍💼 Admin Panel"
    )

    users_df = pd.read_csv(
        os.path.join(
            DATA_PATH,
            "users.csv"
        )
    )

    st.metric(
        "Total Users",
        len(users_df)
    )
    col1, col2, col3 = st.columns(3)

    favorites_df = pd.read_csv(
        os.path.join(
            DATA_PATH,
            "favorites.csv"
        )
    )

    watchlist_df = pd.read_csv(
        os.path.join(
            DATA_PATH,
            "watchlist.csv"
        )
    )

    seen_df = pd.read_csv(
        os.path.join(
            DATA_PATH,
            "seen_movies.csv"
        )
    )

    with col1:

        st.metric(
            "❤️ Favorites",
            len(favorites_df)
        )
        with st.expander(
            f"❤️ Favorites ({len(favorites_df)})"
        ):

            for movie in favorites_df["movie"].unique():

                st.write(
                    "🎬",
                    movie
                )
    with col2:

        st.metric(
            "📋 Watchlist",
            len(watchlist_df)
        )
        with st.expander(
            f"📋 Watchlist ({len(watchlist_df)})"
        ):

            for movie in watchlist_df["movie"].unique():

                st.write(
                    "🎬",
                    movie
                )
    with col3:

        st.metric(
            "✅ Seen Movies",
            len(seen_df)
        )
        with st.expander(
            f"✅ Seen Movies ({len(seen_df)})"
        ):

            for _, row in seen_df.iterrows():

                st.write(
                    f"🎬 {row['movie']} | ⭐ {row['rating']}"
                )
        st.markdown("---")

    history_df = pd.read_csv(
        os.path.join(
            DATA_PATH,
            "search_history.csv"
        )
    )

    left_col, right_col = st.columns(2)

    with left_col:

        st.subheader(
            "❤️ Most Favorited Movies"
        )

        top_favorites = (
            favorites_df["movie"]
            .value_counts()
            .reset_index()
        )

        top_favorites.columns = [
            "Movie",
            "Count"
        ]

        st.dataframe(
            top_favorites,
            use_container_width=True
        )

    with right_col:

        st.subheader(
            "🔥 Top Searches"
        )

        top_searches = (
            history_df["movie"]
            .value_counts()
            .reset_index()
        )

        top_searches.columns = [
            "Movie",
            "Count"
        ]

        st.dataframe(
            top_searches,
            use_container_width=True
        )

    st.markdown("---") 

    st.subheader(
        "👥 Registered Users"
    )

    st.dataframe(
        users_df
    )
    st.markdown("---")

    st.subheader(
        "🗑 Delete User"
    )

    user_to_delete = st.selectbox(
        "Select User",
        users_df["email"]
    )

    if st.button(
        "Delete Selected User"
    ):

        if user_to_delete == "admin@gmail.com":

            st.warning(
                "Admin account cannot be deleted."
            )

        else:

            updated_users = users_df[
                users_df["email"] != user_to_delete
            ]

            updated_users.to_csv(
                os.path.join(
                    DATA_PATH,
                    "users.csv"
                ),
                index=False
            )

            st.success(
                "User Deleted Successfully"
            )

            st.rerun()

    
# ==================================================
# REGISTER
# ==================================================

elif menu == "Register":

    st.header("📝 Create Account")

    name = st.text_input(
        "Full Name"
    )

    email = st.text_input(
        "Email"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button(
        "Create Account",
        key="register_form"
    ):
        if register_user(
            name,
            email,
            password
        ):

            st.success(
                "Registration Successful"
            )

        else:

            st.error(
                "Email already exists."
            )

# ==================================================
# LOGIN
# ==================================================

elif menu == "Login":

    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        st.markdown("""
        <div style="text-align:center;">
            <h1>🔐</h1>
            <h2>LOGIN</h2>
        </div>
        """, unsafe_allow_html=True)

        email = st.text_input(
            "Email",
            placeholder="Enter your email"
        )

        password = st.text_input(
            "Password",
            placeholder="Enter password",
            type="password"
        )

        if st.button(
            "LOGIN",
            key="login_form",
            use_container_width=True
        ):

            user = login_user(
                email,
                password
            )

            if user is not None:

                st.session_state.logged_in = True
                st.session_state.user_email = user["email"]
                st.session_state.role = user["role"]

                st.session_state.menu = "Dashboard"
                st.rerun()

            else:

                st.error(
                    "Invalid Email or Password"
                )

# ==================================================
# LOGOUT
# ==================================================

        elif menu == "Logout":

            st.session_state.logged_in = False

            st.session_state.role = "user"

            if "user_email" in st.session_state:

                del st.session_state.user_email

            st.rerun()