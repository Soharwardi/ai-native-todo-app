# AI-Native Todo Application - Frontend

This is the Next.js frontend for the AI-Native Todo Application, part of a spec-driven, full-stack application that evolves from a console app to a cloud-native, AI-powered system.

## Overview

The frontend is built with:
- Next.js 14+ with App Router
- TypeScript
- Tailwind CSS for styling
- React for UI components
- API integration with the FastAPI backend

## Features

- User authentication (login/register)
- Task management (create, read, update, delete)
- User profile management
- Responsive design for all device sizes
- Modern UI with clean aesthetics

## Project Structure

```
frontend/
├── app/                    # Next.js App Router pages
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Home page
│   ├── auth/               # Authentication pages
│   ├── dashboard/          # Dashboard page
│   └── profile/            # Profile page
├── components/             # Reusable UI components
│   └── ui/                 # Base UI components
├── lib/                    # Utility functions
│   └── api.ts              # API client for backend communication
├── public/                 # Static assets
└── styles/                 # Global styles
```

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

1. Clone the repository
2. Navigate to the `frontend` directory
3. Install dependencies:

```bash
npm install
# or
yarn install
```

### Environment Variables

Create a `.env.local` file in the root of the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Running the Development Server

```bash
npm run dev
# or
yarn dev
```

The application will be available at http://localhost:3000

## API Integration

The frontend communicates with the backend API through the `lib/api.ts` client, which provides methods for:

- Authentication (register, login, profile)
- Task management (create, read, update, delete)
- Error handling and token management

## Components

- `components/ui/Button.tsx` - Reusable button component
- `app/components/*` - Page-specific components (to be implemented)

## Styling

The application uses Tailwind CSS for styling with a consistent design system. Global styles are defined in `app/globals.css`.

## Next Steps

- Implement complete API integration with the backend
- Add form validation
- Implement proper error boundaries
- Add loading states and optimistic updates
- Create additional UI components as needed
- Implement AI chatbot interface (Phase III)