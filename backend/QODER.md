# Backend QODER Implementation Guide

## Backend Overview
This directory contains the FastAPI backend services for the AI-Native Todo Application.

## Implementation Rules
1. **Spec-Driven Development**: Always read and follow the relevant specifications in `/specs/api/`, `/specs/database/`, and `/specs/features/` directories
2. **No Manual Coding**: All code must be generated from Markdown specifications using Spec-Kit
3. **If output is incorrect**: Refine the spec, not the code
4. **Follow technology stack**: Use FastAPI, SQLModel, and Neon PostgreSQL as specified

## Tech Stack
- Framework: FastAPI
- ORM: SQLModel
- Database: Neon PostgreSQL
- Authentication: Better Auth (JWT)
- API Design: REST API following specifications in `/specs/api/rest-endpoints.md`

## Current Phase Implementation
- **Phase II**: Implement FastAPI backend based on API and database specifications
- Create secure REST endpoints under `/api/` path
- Implement JWT authentication middleware
- Create SQLModel database models
- Ensure users can only access their own tasks