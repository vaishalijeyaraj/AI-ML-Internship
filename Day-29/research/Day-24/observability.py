"""Logging AROUND Day-23's agents, without editing them.

wrap_agents() wraps each real agent before it is handed to Day-23's build_graph(). The wrapper
logs start / completion / failure and then lets the original exception continue, so Day-23's own
error handling (guarded) behaves exactly as before.
log_run() logs what Day-23's run_and_record() captured: coordinator routing, revisions, printed
[RETRY] notices and recorded errors.
"""
import functools
import logging
import time

agent_log = logging.getLogger("research.agents")
workflow_log = logging.getLogger("research.workflow")

QUIET_STATUSES = ("approved",)


def logged(name: str, agent):
    """Return `agent` wrapped with start / completion / failure logging."""

    @functools.wraps(agent)
    def wrapper(*args, **kwargs):
        agent_log.info("%s started", name)
        state = args[0] if args else None
        if isinstance(state, dict) and "findings" in state:  # the planner is given a question, not a state
            agent_log.debug("%s input: %d finding(s), %d claim(s), revision %s", name,
                            len(state["findings"]), len(state["claims"]), state.get("revision_count"))
        began = time.perf_counter()
        try:
            result = agent(*args, **kwargs)
        except Exception as error:
            agent_log.error("%s failed after %.2fs: %s: %s", name, time.perf_counter() - began,
                            type(error).__name__, error, exc_info=True)
            raise
        agent_log.info("%s completed in %.2fs", name, time.perf_counter() - began)
        return result

    return wrapper


def wrap_agents(agents: dict) -> dict:
    """Wrap every callable agent in a {"planner": fn, "research": fn, ...} mapping."""
    return {key: logged(key, fn) if callable(fn) else fn for key, fn in agents.items()}


def log_run(final: dict, steps: list) -> None:
    """Log the routing, revisions, retries and errors of one finished run."""
    for line in final["trace"]:
        if line.startswith("coordinator"):
            workflow_log.info(line)
    if final["revision_count"]:
        workflow_log.warning("revisions used: %d", final["revision_count"])
    for step in steps:
        for note in step["notes"]:  # e.g. the Critic's printed "[RETRY] ..." line
            workflow_log.warning("step %d (%s): %s", step["step"], step["agent"], note)
        for error in step["errors"]:
            workflow_log.warning("step %d (%s) recorded: %s", step["step"], step["agent"], str(error)[:300])
    if final["status"] in QUIET_STATUSES:
        workflow_log.info("run finished with status %s", final["status"])
    else:
        workflow_log.warning("run ended with status %s", final["status"])
