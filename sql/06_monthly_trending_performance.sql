SELECT
    publish_year,
    publish_month,
    COUNT(DISTINCT video_id) AS unique_videos,
    COUNT(*) AS total_trending_records,
    SUM(views) AS total_views,
    ROUND(AVG(views), 2) AS average_views
FROM processed_parquet
GROUP BY
    publish_year,
    publish_month
ORDER BY
    publish_year,
    publish_month;