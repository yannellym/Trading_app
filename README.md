# Options Trading Assistant (IBKR Paper-ready)

This repo is a paper-trading assistant that suggests option trades, computes PoP, and integrates with IBKR Client Portal Gateway (paper mode).

Quickstart:
1. Install & run IBKR Client Portal Gateway in paper mode (see docs/IBKR_GATEWAY_SETUP.md)
2. Copy .env.example -> .env and edit values.
3. Start backend: `cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000`
4. Start frontend: `cd frontend && npm install && npm start`
5. Open http://localhost:3000

This project is paper-first. Read the docs for IBKR setup.
# Trading_app
