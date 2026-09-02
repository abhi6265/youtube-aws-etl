SELECT
    channel_title,
    COUNT(DISTINCT video_id) AS unique_videos,
    COUNT(*) AS total_trending_records,
    ROUND(AVG(views), 2) AS average_views,
    ROUND(
        AVG(
            (
                CAST(likes AS DOUBLE)
                + CAST(dislikes AS DOUBLE)
                + CAST(comment_count AS DOUBLE)
            ) / NULLIF(views, 0) * 100
        ),
        2
    ) AS average_engagement_rate
FROM processed_parquet
WHERE views > 10000
GROUP BY channel_title
HAVING COUNT(DISTINCT video_id) >= 3
ORDER BY average_engagement_rate DESC
LIMIT 10;