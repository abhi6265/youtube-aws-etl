SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT video_id) AS unique_videos,
    COUNT(DISTINCT channel_title) AS unique_channels,
    COUNT(DISTINCT category_id) AS unique_categories,
    MIN(publish_time) AS earliest_publish_time,
    MAX(publish_time) AS latest_publish_time
FROM processed_parquet;