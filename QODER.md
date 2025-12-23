# QODER Implementation Guide

## Project Overview
This is a Spec-Driven, AI-Native Todo Application that evolves from a simple console app into a cloud-native, AI-powered, event-driven system deployed on Kubernetes.

## Implementation Rules
1. **Spec-Driven Development**: Always read and follow the relevant specifications in `/specs/` directory
2. **No Manual Coding**: All code must be generated from Markdown specifications using Spec-Kit
3. **If output is incorrect**: Refine the spec, not the code
4. **Follow repository structure**: Respect the monorepo layout as defined in project instructions

## Directory Structure
- `/.spec-kit/` - Spec-Kit configuration
- `/specs/` - All project specifications
- `/frontend/` - Next.js frontend application
- `/backend/` - FastAPI backend services
- Root directory - Contains main project files and configuration

## Current Phase Implementation
- **Phase I**: Implement Python Console Todo App based on `/specs/features/task-crud.md`
- Always read relevant specs before implementing any feature
- Generate clean, well-structured Python code following the specifications