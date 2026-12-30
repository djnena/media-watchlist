from models import Movie, TvShow, Media, Actor

dicaprio = Actor("Leonardo", "DiCaprio", 1974)
hardy = Actor("Tom", "Hardy", 1977)
cranston = Actor("Bryan", "Cranston", 1956)
paul = Actor("Aaron", "Paul", 1979)
song = Actor("Song", "Kang-ho", 1967)
harris = Actor("Jared", "Harris", 1961)


watchlist: list[Media] = [
      Movie("Inception", "Christopher Nolan", 2010, 148, 8.8,[dicaprio,hardy]),
      TvShow("Breaking Bad", "Vince Gilligan", 2008, 62, 47, 9.5,[cranston,paul]),
      Movie("Parasite", "Bong Joon-Ho", 2019, 132, 8.5,[song]),
      TvShow("Chernobyl", "Craig Mazin", 2019, 5, 65, 9.3,[harris]),
] # type: ignore

total_minutes = 0

for item in watchlist:
      print(item)
      total_minutes+=item.get_total_duration_min()
      
print("-" * 60)
print(f"Total watch time: {total_minutes} minutes")

