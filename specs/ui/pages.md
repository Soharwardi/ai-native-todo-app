# UI Pages Specification - Phase II

## Purpose
Define the page structure and routing for the Next.js frontend application with App Router. This specification outlines the main pages, their functionality, and how they connect to the backend API.

## Technology Stack
- **Framework**: Next.js 14+ with App Router
- **Routing**: App Router file-based routing system
- **Authentication**: Integration with Better Auth for protected routes
- **Data Fetching**: Server-side rendering and client-side API calls

## Page Structure (App Router)

### Root Directory Files
- `app/layout.tsx` - Root layout with global styles and metadata
- `app/page.tsx` - Landing/home page
- `app/globals.css` - Global styles
- `app/not-found.tsx` - 404 error page

### Main Page Routes

#### 1. Home Page
- **Path**: `/`
- **File**: `app/page.tsx`
- **Purpose**: Landing page for unauthenticated users
- **Features**:
  - Application overview and benefits
  - Call-to-action buttons to login/register
  - Feature highlights
  - Responsive design
- **Authentication**: Public (no authentication required)
- **Data Requirements**: Static content only
- **Components Used**: MainLayout, HeroSection, FeaturesSection, CTASection

#### 2. Authentication Pages
- **Path**: `/auth`
- **Files**: 
  - `app/auth/page.tsx` - Combined login/register page
  - `app/auth/login/page.tsx` - Login page (optional)
  - `app/auth/register/page.tsx` - Registration page (optional)
- **Purpose**: User authentication flows
- **Features**:
  - Login form with email/password
  - Registration form with validation
  - Password reset functionality
  - Social login options (if applicable)
  - Error handling and validation
- **Authentication**: Public (no authentication required)
- **Data Requirements**: Form validation, API calls to auth endpoints
- **Components Used**: AuthLayout, LoginForm, RegisterForm, ErrorMessage

#### 3. Dashboard Page
- **Path**: `/dashboard`
- **File**: `app/dashboard/page.tsx`
- **Purpose**: Main application interface for authenticated users
- **Features**:
  - Task creation form
  - Task list with filtering and sorting
  - Task statistics and overview
  - Welcome message with user name
  - Empty state handling
  - Loading states
- **Authentication**: Protected (requires authentication)
- **API Endpoints**:
  - GET `/api/tasks` - Fetch user tasks
  - POST `/api/tasks` - Create new task
  - PUT `/api/tasks/{id}` - Update task
  - DELETE `/api/tasks/{id}` - Delete task
  - PATCH `/api/tasks/{id}` - Update task status
- **Data Requirements**: User's tasks, task statistics
- **Components Used**: MainLayout, TaskForm, TaskList, TaskStats, LoadingSpinner

#### 4. Profile Page
- **Path**: `/profile`
- **File**: `app/profile/page.tsx`
- **Purpose**: User profile management
- **Features**:
  - User information display
  - Profile editing form
  - Account settings
  - Security settings
  - Account deletion option
- **Authentication**: Protected (requires authentication)
- **API Endpoints**:
  - GET `/api/auth/profile` - Fetch user profile
  - PUT `/api/auth/profile` - Update user profile
- **Data Requirements**: User profile information
- **Components Used**: MainLayout, ProfileForm, SuccessMessage, ErrorMessage

#### 5. Task Detail Page
- **Path**: `/tasks/[id]`
- **File**: `app/tasks/[id]/page.tsx`
- **Purpose**: Detailed view of a single task
- **Features**:
  - Task information display
  - Task editing interface
  - Task completion toggle
  - Task deletion option
  - Back to dashboard link
- **Authentication**: Protected (requires authentication)
- **API Endpoints**:
  - GET `/api/tasks/{id}` - Fetch specific task
  - PUT `/api/tasks/{id}` - Update task
  - DELETE `/api/tasks/{id}` - Delete task
- **Data Requirements**: Specific task information
- **Components Used**: MainLayout, TaskForm, TaskItem, ErrorMessage

#### 6. Settings Page
- **Path**: `/settings`
- **File**: `app/settings/page.tsx`
- **Purpose**: Application settings and preferences
- **Features**:
  - Theme selection (light/dark mode)
  - Notification preferences
  - Account management
  - Privacy settings
- **Authentication**: Protected (requires authentication)
- **Data Requirements**: User preferences and settings
- **Components Used**: MainLayout, SettingsForm, SuccessMessage

### Error Pages
- **Path**: `/not-found`
- **File**: `app/not-found.tsx`
- **Purpose**: 404 Not Found page
- **Features**:
  - Clear error message
  - Navigation back to home
  - Search functionality
- **Components Used**: MainLayout, ErrorMessage

## Authentication Flow Implementation

### Protected Route Handling
- Create `app/components/ProtectedRoute.tsx` component
- Use Next.js middleware for server-side auth checks
- Redirect unauthenticated users to `/auth`
- Maintain return URL for redirect after login

### Authentication State Management
- Use Better Auth for session management
- Implement custom hooks for auth state
- Handle token expiration and refresh
- Provide auth context to all components

## Data Flow and API Integration

### Server Components
- Use server components for initial data fetching
- Implement proper error handling in server components
- Use `async/await` for API calls in server components
- Cache data appropriately using Next.js caching

### Client Components
- Use client components for interactive elements
- Implement API calls using fetch or custom hooks
- Handle loading and error states appropriately
- Implement optimistic updates where appropriate

### API Integration Pattern
```typescript
// Example pattern for API integration
interface ApiResponse<T> {
  data?: T;
  error?: string;
  success: boolean;
}

// Server component example
async function getTasks(): Promise<ApiResponse<Task[]>> {
  const response = await fetch(`${process.env.API_BASE_URL}/api/tasks`, {
    headers: {
      'Authorization': `Bearer ${authToken}`,
    },
  });
  
  if (!response.ok) {
    return { error: 'Failed to fetch tasks', success: false };
  }
  
  const tasks = await response.json();
  return { data: tasks, success: true };
}
```

## SEO and Metadata
- Implement proper meta tags for each page
- Include Open Graph tags for social sharing
- Implement canonical URLs
- Include proper title and description tags
- Use Next.js metadata API for dynamic metadata

## Performance Optimization
- Implement code splitting at the page level
- Use Next.js Image optimization
- Implement proper caching strategies
- Optimize bundle size with tree shaking
- Implement lazy loading for non-critical components

## Error Handling Strategy
- Implement global error boundaries
- Handle API errors gracefully
- Provide user-friendly error messages
- Implement retry mechanisms for failed requests
- Log errors appropriately

## Implementation Requirements
- Use TypeScript for all page components
- Implement proper loading states
- Include comprehensive error handling
- Follow Next.js App Router best practices
- Ensure all pages are responsive
- Implement proper accessibility features
- Include proper testing setup
- Use Next.js built-in image optimization
- Implement proper SEO metadata for each page