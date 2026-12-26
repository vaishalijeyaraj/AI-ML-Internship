"""Root conftest: link Day-23 BEFORE any test module is imported."""
import day23_link  # noqa: F401  (adds the sibling Day-23 to sys.path; disables bytecode writing)
