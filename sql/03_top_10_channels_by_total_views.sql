SELECT
    channel_title,
    SUM(views) AS total_views,
    COUNT(*) AS total_trending_records,
    COUNT(DISTINCT video_id) AS unique_videos
FROM processed_parquet
GROUP BY channel_title
ORDER BY total_views DESC
LIMIT 10;