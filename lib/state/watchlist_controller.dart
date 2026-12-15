import 'package:flutter/foundation.dart';

import '../models/movie.dart';

/// Owns the shared, in-memory watchlist for one app session.
class WatchlistController extends ChangeNotifier {
  final List<Movie> movies;

  WatchlistController(this.movies);

  List<Movie> get savedMovies => [
    for (final movie in movies)
      if (movie.isWatchlisted) movie,
  ];

  void toggle(Movie movie) {
    if (!movies.contains(movie)) return;
    movie.isWatchlisted = !movie.isWatchlisted;
    notifyListeners();
  }
}
