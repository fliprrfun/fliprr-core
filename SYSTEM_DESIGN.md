# C4 Container Level: Fliprr System Deployment

## Purpose

This document outlines the high-level container architecture for the Fliprr platform. It details how the mobile-first frontend interacts with the serverless edge API, the AI taste computation engine, and the Solana blockchain infrastructure.

## Container Diagram

```mermaid
C4Container
    title Container Diagram for Fliprr Platform

    Person(user, "Trenches Flipper", "Swipes tokens and trains the AI taste profile")
    
    System_Boundary(fliprr_system, "Fliprr System") {
        Container(pwa, "Mobile PWA", "Next.js, React, Tailwind", "Provides the swipe interface and real-time portfolio tracking")
        Container(api, "Edge API", "Vercel Edge Functions, TypeScript", "Handles authentication, swipe telemetry, and trade routing")
        ContainerDb(database, "Encrypted Database", "PostgreSQL", "Stores user taste profiles, swipe history, and muted devs")
        Container(taste_engine, "AI Taste Engine", "Python", "Computes tag affinity and ranks the token feed per user")
    }
    
    System_Ext(phantom, "Wallet Infrastructure", "Phantom / Embedded", "Signs transaction payloads")
    System_Ext(solana_rpc, "Solana Mainnet RPC", "Helius / Triton", "Streams new token pair data via webhooks")
    System_Ext(jupiter, "Jupiter Aggregator", "DeFi Protocol", "Executes batched token swaps with slippage protection")

    Rel(user, pwa, "Views cards and swipes", "HTTPS")
    Rel(pwa, api, "Submits actions, requests feed", "JSON/HTTPS")
    Rel(pwa, phantom, "Requests transaction signature", "Deep Link / SDK")
    Rel(api, database, "Reads/Writes user metrics", "SQL/TLS")
    Rel(api, taste_engine, "Triggers profile recalculation", "gRPC")
    Rel(taste_engine, database, "Updates affinity scores", "SQL/TLS")
    Rel(api, solana_rpc, "Listens for new pairs", "WebSockets/Webhooks")
    Rel(phantom, jupiter, "Submits signed trades", "RPC")
```

## Containers

### Mobile PWA
- **Name**: Fliprr Mobile PWA
- **Description**: The primary user interface designed for mobile web. It implements the high-performance swipe gesture mechanics.
- **Technology**: Next.js, React, Framer Motion.
- **Deployment**: Vercel Edge Network.

### Edge API
- **Name**: Fliprr Edge API
- **Description**: The central nervous system routing requests from the PWA to the database and blockchain.
- **Technology**: Node.js, TypeScript.
- **Deployment**: Serverless Functions.

### Encrypted Database
- **Name**: Core Database
- **Description**: Persists all user configurations, historical swipe data, P/L tracking, and algorithm weights.
- **Technology**: PostgreSQL (Managed).
- **Deployment**: AWS RDS / Supabase Postgres.

### AI Taste Engine
- **Name**: Taste Computation Engine
- **Description**: Processes asynchronous background tasks to update user tag affinities based on their recent swipe actions.
- **Technology**: Python, Pandas.
- **Deployment**: Dockerized Microservice on AWS ECS.

## External Systems

### Solana RPC
Provides real-time indexing of new Pump.fun and Raydium pairs to populate the firehose before the AI filters it.

### Jupiter Aggregator
Handles the actual swap execution to guarantee optimal routing and mitigate MEV front-running for Fliprr users.
