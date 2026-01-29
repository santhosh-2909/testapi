# Agentic Honeypot - Copilot Instructions

## Project Overview
This is an agentic honeypot system designed for conference paper research. The project explores how AI agents interact with honeypot traps and monitoring systems. Currently in early development with foundational structure being established.

## Architecture
- **Workspace**: Multi-folder setup referencing external components and services from squeeze-&-pay project
- **App Layer**: Main Python application in `/app` with schema definitions
- **Infrastructure**: Minimal structure; focus on building core agent interaction logic

### Key Directory Structure
- `app/` - Main application code
  - `main.py` - Entry point (currently empty, ready for implementation)
  - `schemas.py` - Data models and validation schemas
- `.github/appmod/` - Reserved for future AppCAT or deployment tooling

## Development Workflow
1. **Setup**: Ensure Python environment is configured for the active workspace folder
2. **Implementation**: Start with schema definitions in `schemas.py` before main logic
3. **Testing**: Add tests alongside features (structure TBD)
4. **Dependencies**: Use requirements.txt or poetry (create as needed)

## Key Conventions
- **Python Version**: Not yet specified; recommend Python 3.9+ for async/modern features
- **Framework**: TBD (likely FastAPI or similar for agent interaction endpoints)
- **Schemas**: Use dataclasses or Pydantic models in `schemas.py` for type safety
- **Agent Communication**: Design with agentic workflows in mind (async, request-response patterns)

## Integration Points
- **External Services**: Connected to squeeze-&-pay components and services (relative path imports)
- **Honeypot Logic**: Design with state tracking and agent behavior logging
- **Monitoring**: Plan for audit trail of agent interactions

## When Adding New Features
1. Define data structures in `schemas.py` first
2. Implement logic in separate modules under `app/`
3. Update `main.py` to wire components
4. Document agent interaction flows with comments
5. Consider honeypot detection/logging side effects

## Next Steps for Agent Contributors
- [ ] Clarify Python version and dependency management
- [ ] Define honeypot interaction protocol (how agents are trapped)
- [ ] Design agent telemetry/logging schema
- [ ] Implement core application logic in `main.py`
