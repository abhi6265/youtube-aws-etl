SELECT
    video_id,
    title,
    channel_title,
    views,
    likes,
    dislikes,
    comment_count,
    ROUND(
        (
            CAST(likes AS DOUBLE) +
            CAST(dislikes AS DOUBLE) +
            CAST(comment_count AS DOUBLE)
        ) / NULLIF(views, 0) * 100,
        2
    ) AS engagement_rate
FROM processed_parquet
WHERE views > 10000
ORDER BY engagement_rate DESC
LIMIT 10;