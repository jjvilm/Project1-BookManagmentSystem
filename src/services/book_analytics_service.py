import numpy as np
from src.domain.book import Book

# Ground rules for  numpy:
# 1. Keep numpy in the service layer ONLY
    # - if you see numpy imports anywhere else, this is a design error
# 2 notice how methods take in books, and return normal datatypes NOT  ndarrays

class BookAnalyticsService:
    # average prices of all books
    def average_price(self, books: list[Book]) -> float:
        prices = np.array([b.price_usd for b in books], dtype=float)
        return float(prices.mean()) # mean is a built in numpy function
    
    # top 10 books by rating, if they  have over 1000 ratings
    def top_rated(self, books: list[Book], min_ratings: int = 1000, limit: int = 10):
        ratings = np.array([b.average_rating for b in books])
        counts = np.array([b.ratings_count for b in books])
     
        # what we have now:
        # books -> books objects
        # ratings -> numbers
        # counts -> numbers

        # vectorized comparison, we only need books with ratings over 1000
        mask = counts >= min_ratings
        # books are still not sorted by popular books
        filteredBooks = np.array(books) [mask] # here mask is applied
        scores = ratings[mask] # this is to keep ratings aligned with filteredBooks
        # reverse the scores to match the order of filteredBooks
        # Now that they are in allignment, we can sort by ratings
        sorted_idx = np.argsort(scores)[::-1] # this gives us a sorting index we can use
        
        # this list returns the bottom list of sorted books, but we need top list
        # so we need to reverse the sorted index
        return filteredBooks[sorted_idx].tolist()[:limit] # we want a list of books, but only up to limit

    # now we  need to come up with a high value score
    # for example, we dont want an expensive book with low ratings
    # value score = rating ( log(ratings_count) ) / price
    def value_scores(self, books: list[Book]) -> dict[str, float]:
        ratings = np.array([b.average_rating for b in books])
        counts = np.array([b.ratings_count for b in books])
        prices = np.array([b.price_usd for b in books])

        scores = (ratings * np.log1p(counts)) / prices

        return {
            book.book_id: float(score)
            # zip iterates over both lists and matches them up
            # zip() will stop automatically when the shortest iterable is exhausted
            # if the same key appears multiple times, the last value for that key will be used. they will be overwritten
            for book, score in zip(books, scores)
        }