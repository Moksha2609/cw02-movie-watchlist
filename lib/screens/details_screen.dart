import 'package:flutter/material.dart';

import '../models/movie.dart';
import '../state/watchlist_controller.dart';

class DetailsScreen extends StatefulWidget {
  final Movie movie;
  final WatchlistController watchlist;

  const DetailsScreen({
    super.key,
    required this.movie,
    required this.watchlist,
  });

  @override
  State<DetailsScreen> createState() => _DetailsScreenState();
}

class _DetailsScreenState extends State<DetailsScreen> {
  @override
  void initState() {
    super.initState();
    widget.watchlist.addListener(_refresh);
  }

  void _refresh() => setState(() {});

  @override
  void didUpdateWidget(covariant DetailsScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.watchlist != widget.watchlist) {
      oldWidget.watchlist.removeListener(_refresh);
      widget.watchlist.addListener(_refresh);
    }
  }

  @override
  void dispose() {
    widget.watchlist.removeListener(_refresh);
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final movie = widget.movie;
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(
        title: Text(movie.title),
        actions: [
          IconButton(
            tooltip: movie.isWatchlisted
                ? 'Remove from watchlist'
                : 'Add to watchlist',
            icon: Icon(
              movie.isWatchlisted ? Icons.bookmark : Icons.bookmark_border,
              color: movie.isWatchlisted ? theme.colorScheme.primary : null,
            ),
            onPressed: () => widget.watchlist.toggle(movie),
          ),
        ],
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Container(
                width: double.infinity,
                padding: const EdgeInsets.symmetric(vertical: 20),
                decoration: const BoxDecoration(
                  gradient: LinearGradient(
                    colors: [Color(0xFF263B50), Color(0xFF162334)],
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                  ),
                ),
                child: Center(
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(12),
                    child: Image.asset(
                      movie.posterPath,
                      height: 280,
                      fit: BoxFit.contain,
                      semanticLabel: '${movie.title} poster',
                    ),
                  ),
                ),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(24, 24, 24, 36),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(movie.title, style: theme.textTheme.headlineMedium),
                    const SizedBox(height: 6),
                    Text(
                      '${movie.year}  •  ${movie.genre}',
                      style: theme.textTheme.bodyLarge?.copyWith(
                        color: theme.colorScheme.primary,
                      ),
                    ),
                    const SizedBox(height: 24),
                    Text('Synopsis', style: theme.textTheme.titleLarge),
                    const SizedBox(height: 8),
                    Text(movie.synopsis, style: theme.textTheme.bodyLarge),
                    const SizedBox(height: 24),
                    Text('Cast', style: theme.textTheme.titleLarge),
                    const SizedBox(height: 10),
                    Wrap(
                      spacing: 8,
                      runSpacing: 8,
                      children: [
                        for (final name in movie.cast) Chip(label: Text(name)),
                      ],
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
