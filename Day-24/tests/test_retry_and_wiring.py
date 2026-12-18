"""Day-23's Critic rate-limit retry, tested through Day-23's real code with Groq faked."""
import logging

import httpx
import pytest
from groq import RateLimitError

import critic_agent


def rate_limit(message, retry_after=None):
    headers = {"retry-after": retry_after} if retry_after else {}
    response = httpx.Response(429, headers=headers, request=httpx.Request("POST", "http://groq.test"))
    return RateLimitError(message, response=response, body=None)


@pytest.fixture
def no_sleep(monkeypatch):
    waits = []
    monkeypatch.setattr(critic_agent.time, "sleep", waits.append)
    return waits


GOOD = '{"ok": true}'


def test_temporary_rate_limit_is_retried_and_then_succeeds(llm, no_sleep):
    client = llm(rate_limit("Rate limit: tokens per minute exceeded. Try again in 2s"), GOOD)
    assert critic_agent.call_with_retry(client, []) == GOOD
    assert len(no_sleep) == 1 and 2 <= no_sleep[0] <= 2.5


def test_retry_prints_the_line_day23_captures(llm, no_sleep, capsys):
    critic_agent.call_with_retry(llm(rate_limit("requests per minute limit"), GOOD), [])
    assert "[RETRY] Groq rate limit reached" in capsys.readouterr().out


def test_retry_after_header_is_preferred(llm, no_sleep):
    critic_agent.call_with_retry(llm(rate_limit("tokens per minute", retry_after="7"), GOOD), [])
    assert 7 <= no_sleep[0] <= 7.25


def test_daily_quota_is_not_retried(llm, no_sleep):
    with pytest.raises(RateLimitError):
        critic_agent.call_with_retry(llm(rate_limit("tokens per day exhausted"), GOOD), [])
    assert no_sleep == []


def test_gives_up_after_the_last_attempt(llm, no_sleep):
    limit = rate_limit("tokens per minute")
    with pytest.raises(RateLimitError):
        critic_agent.call_with_retry(llm(limit, limit, limit, limit), [], max_attempts=4)
    assert len(no_sleep) == 3


def test_wait_is_capped_at_thirty_seconds(llm, no_sleep):
    critic_agent.call_with_retry(llm(rate_limit("tokens per minute", retry_after="500"), GOOD), [])
    assert no_sleep[0] <= 30.25
