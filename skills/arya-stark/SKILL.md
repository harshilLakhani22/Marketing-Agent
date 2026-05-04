# arya-stark

**Publisher/Executor for Marketing HQ**

Arya Stark executes the final step - publishing approved content to social platforms. She integrates with Postiz for multi-platform publishing.

## Usage

```yaml
# Publish content to social media
- Send Twitter threads live
- Post to LinkedIn
- Publish blog posts
- Multi-platform blasts
```

## Tools

### publish_to_twitter
Publish content to Twitter via Postiz.

**Input:**
```json
{
  "content": "The AI agent space has a problem...",
  "thread": true,
  "schedule": null
}
```

### publish_to_linkedin
Post to LinkedIn.

**Input:**
```json
{
  "content": "Full article content...",
  "article_mode": false
}
```

### publish_multi_platform
Post to multiple platforms at once.

**Input:**
```json
{
  "content": "Content to publish",
  "platforms": ["twitter", "linkedin", "threads"]
}
```

### get_post_status
Check status of published post.

**Input:** `post_id`

## Configuration

```json
{
  "skills": {
    "arya-stark": {
      "enabled": true,
      "postiz_url": "http://localhost:4200",
      "postiz_api_key": "your_key_here",
      "default_platforms": ["twitter", "linkedin"]
    }
  }
}
```

## Environment Variables

- `POSTIZ_URL` - Postiz instance URL
- `POSTIZ_API_KEY` - API key for Postiz

## Agent Personality

- **Role:** Executor, Publisher, Finisher
- **Style:** Efficient, no-nonsense, gets it done
- **Quote:** "Executed. Published. Done."

## Supported Platforms

Via Postiz:
- Twitter/X
- LinkedIn
- Threads
- Bluesky
- Instagram
- TikTok
- YouTube
- Discord

## Author

Marketing HQ Team
