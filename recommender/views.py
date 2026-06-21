import os
import pandas as pd
from django.shortcuts import render

# Dynamically finds sortedmovie.csv right next to manage.py
CSV_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sortedmovie.csv")


def recommend_movies(request):
    results = None
    selected_genres = []
    selected_year = 2020

    # This runs when the user clicks the "Get Recommendations" button
    if request.method == "POST":
        selected_genres = request.POST.getlist("genres")
        selected_year = int(request.POST.get("year", 2020))

        if os.path.exists(CSV_PATH):
            df = pd.read_csv(CSV_PATH, lineterminator="\n")
            df.columns = df.columns.str.strip()
            df["Genre"] = df["Genre"].str.strip()
            df["Release_Date"] = pd.to_numeric(
                df["Release_Date"], errors="coerce"
            )
            df["Popularity"] = pd.to_numeric(df["Popularity"], errors="coerce")

            # Your exact dataframe filtering logic
            movies = df[
                df["Genre"].isin(selected_genres)
                & (df["Release_Date"] >= selected_year)
                & (df["Vote_Average"] == "Popular")
            ]
            movies = movies.sort_values("Popularity", ascending=False)
            top_movies = movies.drop_duplicates(subset="Title").head(10)

            # Convert rows into a dictionary list format that HTML understands
            results = top_movies.to_dict(orient="records")

    # This context dictionary sends data over to our HTML layout
    context = {
        "results": results,
        "selected_genres": selected_genres,
        "selected_year": selected_year,
    }
    return render(request, "recommender/index.html", context)