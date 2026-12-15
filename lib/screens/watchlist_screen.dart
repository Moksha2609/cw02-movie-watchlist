import 'package:flutter/material.dart';

import '../state/watchlist_controller.dart';
import 'details_screen.dart';

class WatchlistScreen extends StatelessWidget {
  final WatchlistController watchlist;

  const WatchlistScreen({super.key, required this.watchlist});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Watchlist')),
      body: ListenableBuilder(
        listenable: watchlist,
        builder: (context, _) {
          final movies = watchlist.savedMovies;
          if (movies.isEmpty) {
            return const Center(
              child: Padding(
                padding: EdgeInsets.all(24),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Icon(Icons.bookmark_border, size: 48),
                    SizedBox(height: 12),
                    Text('Your watchlist is empty'),
                    SizedBox(height: 6),
                    Text(
                      'Open a movie and tap the bookmark to save it.',
                      textAlign: TextAlign.center,
                    ),
                  ],
                ),
              ),
            );
          }
          return ListView.separated(
            padding: const EdgeInsets.all(20),
            itemCount: movies.length,
            separatorBuilder: (_, _) => const SizedBox(height: 12),
            itemBuilder: (context, index) {
              final movie = movies[index];
              return Card(
                child: ListTile(
                  contentPadding: const EdgeInsets.all(12),
                  leading: ClipRRect(
                    borderRadius: BorderRadius.circular(6),
                    child: Image.asset(
                      movie.posterPath,
                      width: 48,
                      height: 68,
                      fit: BoxFit.cover,
                    ),
                  ),
                  title: Text(movie.title),
                  subtitle: Text('${movie.year}  •  ${movie.genre}'),
                  trailing: const Icon(Icons.chevron_right),
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) =>
                          DetailsScreen(movie: movie, watchlist: watchlist),
                    ),
                  ),
                ),
              );
            },
          );
        },
      ),
    );
  }
}
