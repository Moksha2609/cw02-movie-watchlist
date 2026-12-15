import '../models/movie.dart';

/// Creates a fresh catalog for each app session or test.
List<Movie> createSampleMovies() => [
  Movie(
    id: 'inception',
    title: 'Inception',
    posterPath: 'assets/images/inception.png',
    year: 2010,
    genre: 'Sci-fi thriller',
    cast: [
      'Leonardo DiCaprio',
      'Joseph Gordon-Levitt',
      'Elliot Page',
      'Tom Hardy',
    ],
    synopsis: 'A skilled thief who steals secrets through dreams is offered a chance to return home. His final job demands that he plant an idea in another person’s mind, and his own memories threaten to unravel the mission.',
  ),
  Movie(
    id: 'matrix',
    title: 'The Matrix',
    posterPath: 'assets/images/matrix.png',
    year: 1999,
    genre: 'Sci-fi action',
    cast: [
      'Keanu Reeves',
      'Laurence Fishburne',
      'Carrie-Anne Moss',
      'Hugo Weaving',
    ],
    synopsis: 'A programmer discovers that his everyday world is a simulation. Guided by a group of rebels, he must decide how far he is willing to go to uncover the truth and challenge the system controlling humanity.',
  ),
  Movie(
    id: 'interstellar',
    title: 'Interstellar',
    posterPath: 'assets/images/interstellar.png',
    year: 2014,
    genre: 'Space adventure',
    cast: [
      'Matthew McConaughey',
      'Anne Hathaway',
      'Jessica Chastain',
      'Michael Caine',
    ],
    synopsis: 'As Earth becomes increasingly difficult to inhabit, a former pilot joins a voyage through a wormhole. The crew searches for a new home for humanity while the passage of time separates them from the people they love.',
  ),
  Movie(
    id: 'arrival',
    title: 'Arrival',
    posterPath: 'assets/images/arrival.png',
    year: 2016,
    genre: 'Sci-fi drama',
    cast: ['Amy Adams', 'Jeremy Renner', 'Forest Whitaker'],
    synopsis: 'When mysterious spacecraft appear around the world, a linguist is recruited to communicate with their visitors. Her work changes how she understands language, memory, and the order of events in her life.',
  ),
  Movie(
    id: 'spirited_away',
    title: 'Spirited Away',
    posterPath: 'assets/images/spirited_away.png',
    year: 2001,
    genre: 'Fantasy animation',
    cast: ['Rumi Hiiragi', 'Miyu Irino', 'Mari Natsuki'],
    synopsis: 'A young girl wanders into a bathhouse for spirits after her parents are transformed. To find a way home, she takes a job there and learns to navigate a world of strange creatures and unexpected friendships.',
  ),
];
