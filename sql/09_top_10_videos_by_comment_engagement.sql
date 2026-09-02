SELECT
    video_id,
    title,
    channel_title,
    views,
    likes,
    comment_count,
    ROUND(
        CAST(comment_count AS DOUBLE)
        / NULLIF(views, 0) * 100,
        2
    ) AS comment_to_view_rate
FROM processed_parquet
WHERE views > 10000
ORDER BY comment_to_view_rate DESC
LIMIT 10;