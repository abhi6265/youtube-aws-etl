select
    category_id,
    sum(views)as total_views,
    COUNT(*) AS total_trending_records,
    COUNT(DISTINCT video_id) AS unique_videos
FROM processed_parquet
GROUP BY category_id
ORDER BY total_views DESC;