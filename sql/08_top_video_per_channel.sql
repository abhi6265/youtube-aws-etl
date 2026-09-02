WITH ranked_videos AS (
    SELECT
        channel_title,
        video_id,
        title,
        views,
        likes,
        comment_count,
        ROW_NUMBER() OVER (
            PARTITION BY channel_title
            ORDER BY views DESC
        ) AS video_rank
    FROM processed_parquet
)
SELECT
    channel_title,
    video_id,
    title,
    views,
    likes,
    comment_count
FROM ranked_videos
WHERE video_rank = 1
ORDER BY views DESC
LIMIT 20;