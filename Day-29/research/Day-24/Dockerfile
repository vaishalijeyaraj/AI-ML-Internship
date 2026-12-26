# syntax=docker/dockerfile:1
#
# Build from the Day-24 folder. The sibling Day-23 folder is added as a NAMED build context,
# so its files are packaged into the image WITHOUT being copied into the Day-24 development folder:
#
#   cd "AI ML Internship/Day-24"
#   docker build --build-context day23=../Day-23 -t research-assistant .
#   docker run --env-file .env -e RAG_URL=http://host.docker.internal:8000 -p 8001:8001 research-assistant
#
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DAY23_PATH=/app/Day-23

WORKDIR /app/Day-24

# Dependencies first (cached layer). Day-24's requirements.txt includes ../Day-23/requirements.txt.
COPY --from=day23 requirements.txt /app/Day-23/requirements.txt
COPY requirements.txt /app/Day-24/requirements.txt
RUN pip install --no-cache-dir -r /app/Day-24/requirements.txt

# Day-23: ONLY the modules the service imports (no .env, runs/, docs or live test scripts).
COPY --from=day23 analyzer_agent.py communication_log.py coordinator_agent.py critic_agent.py \
     research_agent.py research_graph.py writer_agent.py /app/Day-23/

# Day-24: ONLY the service files (no tests, no .env).
COPY api.py config.py day23_link.py logging_config.py observability.py /app/Day-24/

# Run as a normal user, not root. logs/ must be writable.
RUN useradd --create-home appuser \
    && mkdir -p /app/Day-24/logs \
    && chown -R appuser /app/Day-24
USER appuser

EXPOSE 8001

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8001/health', timeout=3).status == 200 else 1)"

# Keys are NOT baked into the image: pass them with --env-file .env
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8001"]
