from app.scraper.twitter_scraper import TwitterScraper
from app.processing.cleaner import clean_text
from app.processing.deduplicator import deduplicate
from app.processing.storage import store_parquet
from app.analysis.vectorizer import tfidf_vectors
from app.analysis.signal_generator import generate_signal
from app.utils.config import HASHTAGS, TWEETS_PER_HASHTAG
from app.utils.logger import logger


def run_pipeline():
    scraper = TwitterScraper()
    all_tweets = []

    for tag in HASHTAGS:
        tweets = scraper.scrape_hashtag(tag, TWEETS_PER_HASHTAG)
        logger.info(f"Scraped {len(tweets)} tweets for {tag}")
        all_tweets.extend(tweets)

    logger.info("Total tweets scraped:", len(all_tweets))

    if not all_tweets:
        raise RuntimeError("SCRAPER RETURNED ZERO TWEETS")

    logger.info(" RAW TWEET SAMPLES:")
    for t in all_tweets[:5]:
        logger.info(repr(t.get("content")))

    for t in all_tweets:
        t["content"] = clean_text(t.get("content", ""))


    logger.info("CLEANED TWEET SAMPLES:")
    for t in all_tweets[:5]:
        logger.info(repr(t.get("content")))


    unique_tweets = deduplicate(all_tweets)
    logger.info("After deduplication:", len(unique_tweets))


    texts = [
        t["content"]
        for t in unique_tweets
        if t.get("content") and len(t["content"].strip()) > 3
    ]

    logger.info("Valid texts after filtering:", len(texts))

    if not texts:
        raise RuntimeError(
            "No valid tweet content available after cleaning. "
            "Pipeline stopped before signal generation."
        )

    vectors = tfidf_vectors(texts)
    generate_signal(vectors)
