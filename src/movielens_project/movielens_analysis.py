import os
import re
import sys
import pytest

class Movies:
    def __init__(self, path):
        self.data = []
        file_path = os.path.join(path, 'movies.csv')
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[1:1001]
            for line in lines:
                parts = re.split(r',(?=(?:"[^"]*"|[^"])*$)', line.strip())
                self.data.append({
                    'movie_id': int(parts[0]),
                    'title': parts[1].strip('"'),
                    'genres': parts[2].split('|')
                })

    def get_movie_titles(self):
        return [m['title'] for m in self.data]
    
    # Bonus method
    def get_movies_by_genre(self, genre):
        return [m['title'] for m in self.data if genre in m['genres']]

class Ratings:
    def __init__(self, path):
        self.data = []
        file_path = os.path.join(path, 'ratings.csv')
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[1:1001]
            for line in lines:
                parts = line.strip().split(',')
                self.data.append({
                    'movie_id': int(parts[1]),
                    'rating': float(parts[2])
                })

    def get_average_ratings(self):
        sums = {}
        counts = {}
        for r in self.data:
            m_id = r['movie_id']
            sums[m_id] = sums.get(m_id, 0) + r['rating']
            counts[m_id] = counts.get(m_id, 0) + 1

        return {m_id: round(sums[m_id] / counts[m_id], 2) for m_id in sorted(sums.keys())}

class Tags:
    def __init__(self, path):
        self.data = []
        file_path = os.path.join(path, 'tags.csv')
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[1:1001]
            for line in lines:
                parts = line.strip().split(',')
                self.data.append({'tag': parts[2]})

    def get_unique_tags(self):
        return sorted(list(set(t['tag'] for t in self.data)))

class Links:
    def __init__(self, path):
        self.data = []
        file_path = os.path.join(path, 'links.csv')
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[1:1001]
            for line in lines:
                parts = line.strip().split(',')
                self.data.append({'imdb_id': parts[1]})

    def get_imdb_links(self):
        return [f"https://www.imdb.com/title/tt{l['imdb_id']}/" for l in self.data]

class Tests:
    """Mandatory testing class for PyTest."""
    def test_movies_return_type(self):
        m = Movies('.')
        assert isinstance(m.get_movie_titles(), list)

    def test_tags_is_sorted(self):
        t = Tags('.')
        tags = t.get_unique_tags()
        assert tags == sorted(tags)

    def test_ratings_logic(self):
        r = Ratings('.')
        avg = r.get_average_ratings()
        assert all(isinstance(v, float) for v in avg.values())

def run_analysis():
    print("MovieLens Module Loaded Successfully.")

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        pytest.main([__file__])
    else:
        run_analysis()