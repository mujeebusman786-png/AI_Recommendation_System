print("hey")
print("WELCOME TO AI MOVIE RECOMMENDATION SYSTEM")
recommendation_movies={
    "Action Movie": ["Rowdy Rathore","Wanted","Singham","Ek Tha Tiger"],
     "Comedy Movie": ["Hera Pheri","Gol Mal","Munna Bhai MBBS","Bheja Fry"],
     "Horror Movie": ["The Conjuring","Ringu","The Exocrist","Hallowen"],
     "Rommantic Movie": ["Love At First Sight","Jab We Met","Kal Ho Naa Ho","Veer Zaara"],
     "Telugu Movie": ["Suriya","Okkadu","Sachien","Rachcha"]
     }
choice= input("choose a movie category (Action movie/Comedy movie/Horror movie/Rommantic movie/Telugu movie):").title()
if choice in recommendation_movies:
    print("\nmovie recommendations:")
    for movie in recommendation_movies[choice]:
        print("__", movie)
else:
    print("sorry this movie is not found")
    