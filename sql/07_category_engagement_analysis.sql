SELECT
    category_id,
    COUNT(DISTINCT video_id) AS unique_videos,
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
GROUP BY category_id
ORDER BY average_engagement_rate DESC;