from youtube_research import research_channel, research_video


def video_info(url):
    return {"id": "abc123", "title": "Public demo", "description": "Write to " + "demo" + "@example.org", "channel": "Open Channel", "webpage_url": url}


def transcript(_video_id):
    return [{"text": "Call " + "+1 555 123 4567", "start": 1.5, "duration": 2.0}]


def test_video_attaches_citations_and_redacts_contacts():
    result = research_video("https://www.youtube.com/watch?v=abc123", metadata_loader=video_info, transcript_loader=transcript)
    assert result["metadata"]["title"]["source_url"].startswith("https://www.youtube.com")
    assert result["metadata"]["description"]["value"] == "Write to [email redacted]"
    assert result["transcript"][0]["text"]["value"] == "Call [phone redacted]"
    assert result["transcript"][0]["start"]["source_url"] == result["metadata"]["title"]["source_url"]


def test_video_can_skip_transcript():
    result = research_video("https://www.youtube.com/watch?v=abc123", include_transcript=False, metadata_loader=video_info)
    assert result["transcript"] == []


def test_channel_is_bounded_and_cited():
    def channel(_url):
        return {"id": "channel-1", "channel": "Open Channel", "webpage_url": "https://www.youtube.com/@open", "entries": [
            {"id": "one", "title": "One", "webpage_url": "https://www.youtube.com/watch?v=one"},
            {"id": "two", "title": "Two", "webpage_url": "https://www.youtube.com/watch?v=two"},
        ]}
    result = research_channel("https://www.youtube.com/@open", limit=1, metadata_loader=channel)
    assert len(result["videos"]) == 1
    assert result["videos"][0]["title"]["value"] == "One"
    assert result["videos"][0]["title"]["source_url"].endswith("v=one")
