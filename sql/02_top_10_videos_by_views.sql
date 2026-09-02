SELECT
    video_id,
    title,
    channel_title,
    category_id,
    views,
    likes,
    dislikes,
    comment_count
FROM processed_parquet
ORDER BY views DESC
LIMIT 10;