/// A movie in the local catalog. The watchlist flag lasts for the app session.
class Movie {
  final String id;
  final String title;
  final String posterPath;
  final List<String> cast;
  final String synopsis;
  final int year;
  final String genre;
  bool isWatchlisted;

  Movie({
    required this.id,
    required this.title,
    required this.posterPath,
    required this.cast,
    required this.synopsis,
    required this.year,
    required this.genre,
    this.isWatchlisted = false,
  });
}
